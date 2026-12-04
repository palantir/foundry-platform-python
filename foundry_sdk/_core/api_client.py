#  Copyright 2024 Palantir Technologies, Inc.
#
#  Licensed under the Apache License, Version 2.0 (the "License");
#  you may not use this file except in compliance with the License.
#  You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
#  Unless required by applicable law or agreed to in writing, software
#  distributed under the License is distributed on an "AS IS" BASIS,
#  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#  See the License for the specific language governing permissions and
#  limitations under the License.


from __future__ import annotations

import contextlib
import functools
import json
import re
from abc import ABC
from abc import abstractmethod
from collections.abc import AsyncIterator
from collections.abc import Awaitable
from collections.abc import Callable
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import datetime
from datetime import timezone
from inspect import isclass
from random import Random
from random import SystemRandom
from types import TracebackType
from types import UnionType
from typing import TYPE_CHECKING
from typing import Annotated
from typing import Any
from typing import Generic
from typing import Literal
from typing import TypeVar
from typing import Union
from typing import cast
from typing import get_args
from typing import get_origin
from urllib.parse import quote

import anyio
import httpx
import pydantic
from retrying import retry  # type: ignore
from typing_extensions import NotRequired
from typing_extensions import ParamSpec
from typing_extensions import TypedDict

from foundry_sdk._core.auth_utils import Auth
from foundry_sdk._core.auth_utils import Token
from foundry_sdk._core.client_init_helpers import create_hostname_supplier
from foundry_sdk._core.config import Config
from foundry_sdk._core.hostname_supplier import EndpointType
from foundry_sdk._core.hostname_supplier import HostnameSupplier
from foundry_sdk._core.http_client import AsyncHttpClient
from foundry_sdk._core.http_client import HttpClient
from foundry_sdk._core.resource_iterator import AsyncResourceIterator
from foundry_sdk._core.resource_iterator import ResourceIterator
from foundry_sdk._core.table import ArrowTableResponse
from foundry_sdk._core.table import ParquetTableResponse
from foundry_sdk._errors import ApiNotFoundError
from foundry_sdk._errors import BadRequestError
from foundry_sdk._errors import ConflictError
from foundry_sdk._errors import ConnectionClosedError
from foundry_sdk._errors import ConnectionError
from foundry_sdk._errors import ConnectTimeout
from foundry_sdk._errors import InternalServerError
from foundry_sdk._errors import NotFoundError
from foundry_sdk._errors import PalantirRPCException
from foundry_sdk._errors import PermissionDeniedError
from foundry_sdk._errors import ProxyError
from foundry_sdk._errors import RateLimitError
from foundry_sdk._errors import ReadTimeout
from foundry_sdk._errors import RequestEntityTooLargeError
from foundry_sdk._errors import SDKInternalError
from foundry_sdk._errors import ServiceUnavailable
from foundry_sdk._errors import StreamConsumedError
from foundry_sdk._errors import UnauthorizedError
from foundry_sdk._errors import UnprocessableEntityError
from foundry_sdk._errors import WriteTimeout
from foundry_sdk._errors import deserialize_error
from foundry_sdk._errors.palantir_qos_exception import QoSDueTo
from foundry_sdk._errors.palantir_qos_exception import QoSRetryHint

# Imported under TYPE_CHECKING to avoid a circular import: sse.py imports from this module.
if TYPE_CHECKING:
    from foundry_sdk._core.sse import AsyncSseContextManager
    from foundry_sdk._core.sse import SseContextManager

QueryParameters = dict[str, Any | list[Any]]


@contextlib.contextmanager
def error_handling():
    try:
        yield
    except httpx.ProxyError as e:
        raise ProxyError(str(e)) from e
    except httpx.ConnectTimeout as e:
        raise ConnectTimeout(str(e)) from e
    except httpx.ConnectError as e:
        raise ConnectionError(str(e)) from e
    except (httpx.ReadError, httpx.WriteError, httpx.RemoteProtocolError) as e:
        raise ConnectionClosedError(str(e)) from e
    except httpx.ReadTimeout as e:
        raise ReadTimeout(str(e)) from e
    except httpx.WriteTimeout as e:
        raise WriteTimeout(str(e)) from e


@contextlib.contextmanager
def redirect_error_handling(request: httpx.Request):
    """Raises ConnectionClosedError if a redirect fails to connect, since the server already received the request."""
    try:
        yield
    except (httpx.ConnectError, httpx.ConnectTimeout, httpx.ProxyError) as e:
        if e.request is request:
            raise
        raise ConnectionClosedError(
            f"Failed to follow redirect to {e.request.url.host}: {e}"
        ) from e


AnyParameters = ParamSpec("AnyParameters")


R = TypeVar("R")


def with_raw_response(
    # HACK: There is no generic way to accept a "type"
    # See https://github.com/python/mypy/issues/9773
    # This is solved in py 3.14 but for now, this allows us to accept a type R
    # The purpose of passing in the response type "R" is so that we can properly
    # type the modified function so that mypy/pyright (and code assist tools)
    # understand the return value
    # For example, if the return type is "User" then the new return type would
    # be "ApiResponse[User]"
    # We can't reliably get it from "func" which doesn't always match the return
    # type of the API (e.g. the iterator response types)
    response_type: Callable[[R], None],
    func: Callable[AnyParameters, Any],
) -> Callable[AnyParameters, ApiResponse[R]]:
    return cast(
        Callable[AnyParameters, ApiResponse[R]],
        functools.partial(func, _sdk_internal={"response_mode": "RAW"}),  # type: ignore
    )


def with_streaming_response(
    # See explanation in "with_raw_response" for why we need to the "response_type" parameter
    response_type: Callable[[R], None],
    func: Callable[AnyParameters, Any],
) -> Callable[AnyParameters, StreamingContextManager[R]]:
    return cast(
        Callable[AnyParameters, StreamingContextManager[R]],
        functools.partial(func, _sdk_internal={"response_mode": "STREAMING"}),  # type: ignore
    )


def async_with_raw_response(
    # See explanation in "with_raw_response" for why we need to the "response_type" parameter
    response_type: Callable[[R], None],
    func: Callable[AnyParameters, Any],
) -> Callable[AnyParameters, Awaitable[AsyncApiResponse[R]]]:
    return cast(
        Callable[AnyParameters, AsyncApiResponse[R]],
        functools.partial(func, _sdk_internal={"response_mode": "RAW"}),  # type: ignore
    )


def async_with_streaming_response(
    # See explanation in "with_raw_response" for why we need to the "response_type" parameter
    response_type: Callable[[R], None],
    func: Callable[AnyParameters, Any],
) -> Callable[AnyParameters, AsyncStreamingContextManager[Awaitable[R]]]:
    return cast(
        Callable[AnyParameters, StreamingContextManager[R]],
        functools.partial(func, _sdk_internal={"response_mode": "STREAMING"}),  # type: ignore
    )


def with_sse_response(
    # See explanation in "with_raw_response" for why we need to the "response_type" parameter
    response_type: Callable[[R], None],
    func: Callable[AnyParameters, Any],
) -> Callable[AnyParameters, SseContextManager[R]]:
    return cast(
        "Callable[AnyParameters, SseContextManager[R]]",
        functools.partial(func, _sdk_internal={"response_mode": "SSE"}),  # type: ignore
    )


def async_with_sse_response(
    # See explanation in "with_raw_response" for why we need to the "response_type" parameter
    response_type: Callable[[R], None],
    func: Callable[AnyParameters, Any],
) -> Callable[AnyParameters, AsyncSseContextManager[R]]:
    return cast(
        "Callable[AnyParameters, AsyncSseContextManager[R]]",
        functools.partial(func, _sdk_internal={"response_mode": "SSE"}),  # type: ignore
    )


ResponseMode = Literal[
    "DECODED", "ITERATOR", "RAW", "STREAMING", "ARROW_TABLE", "PARQUET_TABLE", "SSE"
]

# Response modes whose body is streamed off the wire rather than buffered. These must enable httpx
# streaming on the request and be fully read before an error response can be inspected.
_STREAMED_RESPONSE_MODES = ("STREAMING", "SSE")


# The SdkInternal dictionary is a flexible way to pass additional information to the API client
# when calling a method. Currently the only use case is setting the response mode but it can easily
# be extended without having to add additional parameters to the method signature.
SdkInternal = TypedDict("SdkInternal", {"response_mode": NotRequired[ResponseMode]})


BaseValueType = Any | type[bytes] | type[pydantic.BaseModel] | None
ValueType = BaseValueType | Annotated[Any, Any]


def _get_annotated_origin(_type: ValueType) -> ValueType:
    """Get the underlying type from an Annotated type"""
    if get_origin(_type) is Annotated:
        args = get_args(_type)
        if args:
            return _get_annotated_origin(args[0])
    return _type


def _get_is_optional(_type: ValueType) -> tuple[bool, ValueType]:
    """Get the underlying type from an Annotated type"""
    if get_origin(_type) in (Union, UnionType):
        args = get_args(_type)
        if len(args) == 2 and type(None) in args:
            return True, _get_annotated_origin(args[0] if args[1] is type(None) else args[1])
    return False, _type


@functools.lru_cache(maxsize=64)
def _get_type_adapter(_type: Any) -> pydantic.TypeAdapter:
    """Get a cached TypeAdapter for the given type"""
    return pydantic.TypeAdapter(cast(Any, _type))


def _decode_value(response_type: ValueType, data: Any) -> Any:
    """Deserialize an already-parsed JSON value into ``response_type``.

    Shared by ``BaseApiResponse.decode`` (whole-body decoding) and the SSE runtime (per-event
    decoding). ``data`` must already be a parsed JSON value (e.g. from ``json.loads``).
    """
    _, _type = _get_is_optional(response_type)
    origin_type = _get_annotated_origin(_type)

    if _type is None:
        return None

    if origin_type is Any:
        return data

    # Check if the type is a BaseModel class
    if isclass(origin_type) and issubclass(origin_type, pydantic.BaseModel):
        return origin_type.model_validate(data)

    adapter = _get_type_adapter(_type)
    return adapter.validate_python(data)


@dataclass(frozen=True)
class RequestInfo:
    method: str
    resource_path: str
    response_type: ValueType
    query_params: QueryParameters
    path_params: dict[str, Any]
    header_params: dict[str, Any]
    body: Any
    request_timeout: int | None
    throwable_errors: dict[str, type[PalantirRPCException]]
    response_mode: ResponseMode | None = None
    endpoint_type: EndpointType = EndpointType.GENERIC

    def update(
        self,
        query_params: dict[str, Any] | None = None,
        header_params: dict[str, Any] | None = None,
        response_mode: ResponseMode | None = None,
    ):
        return RequestInfo(
            method=self.method,
            resource_path=self.resource_path,
            response_type=self.response_type,
            query_params={**self.query_params, **(query_params or {})},
            path_params=self.path_params,
            header_params={**self.header_params, **(header_params or {})},
            body=self.body,
            request_timeout=self.request_timeout,
            throwable_errors=self.throwable_errors,
            response_mode=(response_mode if response_mode is not None else self.response_mode),
            endpoint_type=self.endpoint_type,
        )

    @classmethod
    def with_defaults(
        cls,
        method: str,
        resource_path: str,
        response_type: ValueType = None,
        query_params: QueryParameters | None = None,
        path_params: dict[str, Any] | None = None,
        header_params: dict[str, Any] | None = None,
        body: Any = None,
        request_timeout: int | None = None,
        throwable_errors: dict[str, type[PalantirRPCException]] | None = None,
        response_mode: ResponseMode | None = None,
        endpoint_type: EndpointType = EndpointType.GENERIC,
    ):
        return cls(
            method=method,
            resource_path=resource_path,
            response_type=response_type,
            query_params=query_params if query_params is not None else {},
            path_params=path_params if path_params is not None else {},
            header_params=header_params if header_params is not None else {},
            body=body,
            request_timeout=request_timeout,
            throwable_errors=throwable_errors if throwable_errors is not None else {},
            response_mode=response_mode,
            endpoint_type=endpoint_type,
        )


T = TypeVar("T")


class BaseApiResponse(Generic[T]):
    def __init__(self, request_info: RequestInfo, response: httpx.Response):
        self._response = response
        self._request_info = request_info

    @property
    def status_code(self) -> int:
        return self._response.status_code

    @property
    def text(self) -> str:
        return self._response.text

    def json(self):
        content_type = self._response.headers.get("content-type")
        if content_type is not None:
            match = re.search(r"charset=([a-zA-Z\-\d]+)[\s;]?", content_type)
        else:
            match = None

        encoding = match.group(1) if match else "utf-8"
        response_text = self._response.content.decode(encoding)
        return json.loads(response_text)

    def decode(self) -> T:
        _type = self._request_info.response_type
        is_optional, _type = _get_is_optional(_type)
        origin_type = _get_annotated_origin(_type)

        if _type is None:
            return cast(T, None)

        if is_optional and self._response.content == b"":
            return cast(T, None)

        if origin_type is bytes:
            return cast(T, self._response.content)

        return cast(T, _decode_value(self._request_info.response_type, self.json()))


class ApiResponse(BaseApiResponse[T], Generic[T]):
    def close(self):
        """Close the response and release the connection. Automatically called if the response
        body is read to completion.
        """
        self._response.close()


class AsyncApiResponse(BaseApiResponse[T], Generic[T]):
    async def aclose(self):
        """Close the response and release the connection. Automatically called if the response
        body is read to completion.
        """
        await self._response.aclose()


class StreamedApiResponse(ApiResponse[T], Generic[T]):
    def __init__(self, request_info: RequestInfo, response: httpx.Response):
        super().__init__(request_info, response)

    def iter_bytes(self, chunk_size: int | None = None) -> Iterator[bytes]:
        """
        :param chunk_size: The number of bytes that should be read into memory for each chunk. If set to None, the data will become available as it arrives in whatever size is sent from the host.
        :type chunk_size: Optional[int]
        """
        try:
            yield from self._response.iter_bytes(chunk_size=chunk_size)
        except httpx.StreamConsumed as e:
            raise StreamConsumedError(str(e)) from e


class AsyncStreamedApiResponse(AsyncApiResponse[T], Generic[T]):
    def __init__(self, request_info: RequestInfo, response: httpx.Response):
        super().__init__(request_info, response)

    async def aiter_bytes(self, chunk_size: int | None = None) -> AsyncIterator[bytes]:
        """
        :param chunk_size: The number of bytes that should be read into memory for each chunk. If set to None, the data will become available as it arrives in whatever size is sent from the host.
        :type chunk_size: Optional[int]
        """
        try:
            async for raw_bytes in self._response.aiter_bytes(chunk_size=chunk_size):
                yield raw_bytes
        except httpx.StreamConsumed as e:
            raise StreamConsumedError(str(e)) from e


class StreamingContextManager(Generic[T]):
    def __init__(self, request_info: RequestInfo, response: ApiResponse):
        self._request_info = request_info
        self._response = response

    def __enter__(self) -> StreamedApiResponse[T]:
        return StreamedApiResponse[T](self._request_info, self._response._response)

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self._response.close()


class AsyncStreamingContextManager(Generic[T]):
    def __init__(self, request_info: RequestInfo, response: Awaitable[AsyncApiResponse]):
        self._request_info = request_info
        self._awaitable_response = response
        self._response: AsyncApiResponse | None = None

    async def __aenter__(self) -> AsyncStreamedApiResponse[T]:
        self._response = await self._awaitable_response
        return AsyncStreamedApiResponse[T](self._request_info, self._response._response)

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        if self._response is not None:
            await self._response.aclose()


class BaseApiClient:
    """
    The API client.

    :param auth: Your auth configuration.
    :param hostname: Your Foundry hostname (for example, "myfoundry.palantirfoundry.com"). This can also include your API gateway service URI.
    :param config: Optionally specify the configuration for the HTTP session.
    """

    def __init__(
        self,
        auth: Auth,
        hostname: str | HostnameSupplier,
        config: Config | None = None,
    ):
        if isinstance(auth, str):
            # This is a common error so we have a special error message
            # for these situations
            raise TypeError(
                "auth must be an instance of UserTokenAuth, ConfidentialClientAuth or "
                "PublicClientAuth, not a string. You likely want to use "
                "UserTokenAuth(token=<TOKEN>)."
            )
        elif not isinstance(auth, Auth):
            raise TypeError(
                "auth must be an instance of UserTokenAuth, ConfidentialClientAuth or "
                f"PublicClientAuth, not an instance of {type(auth).__name__}."
            )

        if config is not None and not isinstance(config, Config):
            raise TypeError(f"config must be an instance of Config, not {type(config)}.")

        if isinstance(hostname, HostnameSupplier):
            hostname_supplier = hostname
        else:
            hostname_supplier = create_hostname_supplier(hostname, config)

        self._auth = auth
        self._hostname_supplier = hostname_supplier
        self._auth._parameterize(hostname_supplier, config)

    def _get_timeout(self, request_info: RequestInfo):
        return (
            httpx.USE_CLIENT_DEFAULT
            if request_info.request_timeout is None
            else request_info.request_timeout
        )

    def _process_query_parameters(self, query_params: QueryParameters):
        result: list[tuple[str, Any]] = []

        for key, value in query_params.items():
            if value is None:
                continue

            if not isinstance(value, list):
                result.append((key, value))
                continue

            # Explode list query parameters
            for inner_value in value:
                result.append((key, inner_value))

        return result

    def _create_url(self, request_info: RequestInfo) -> str:
        resource_path = request_info.resource_path
        path_params = request_info.path_params

        for k, v in path_params.items():
            # the "safe" option defaults to "/"
            # this does not work with the backend which expects "/" characters to be encoded
            resource_path = resource_path.replace(f"{{{k}}}", quote(v, safe=""))

        base_url = self._hostname_supplier.get_endpoint(request_info.endpoint_type)
        return f"{base_url}{resource_path}"

    def _create_headers(self, request_info: RequestInfo, token: Token) -> dict[str, Any]:
        return {
            "Authorization": "Bearer " + token.access_token,
            # Passing in None leads to this
            # Header value must be str or bytes, not <class 'NoneType'>
            **{
                key: (
                    value.astimezone(timezone.utc).isoformat()
                    if isinstance(value, datetime)
                    else value if isinstance(value, (bytes, str)) else json.dumps(value)
                )
                for key, value in request_info.header_params.items()
                if value is not None
            },
        }

    def _handle_error(self, req: RequestInfo, res: httpx.Response):
        """Call this method if there is an error in the response. At this point, the response
        should have already been fully received.
        """
        if res.status_code == 404 and not res.text:
            raise ApiNotFoundError(
                f'The request to "{req.resource_path}" returned a 404 status code '
                "with no response body. This likely indicates that the API is not yet "
                "available on your Foundry instance."
            )

        if res.status_code == 429:
            raise RateLimitError(
                res.text,
                reason="client-qos-response",
                retry_hint=QoSRetryHint.from_headers(res.headers),
                due_to=QoSDueTo.from_headers(res.headers),
            )
        elif res.status_code == 503:
            raise ServiceUnavailable(
                res.text,
                reason="client-qos-response",
                retry_hint=QoSRetryHint.from_headers(res.headers),
                due_to=QoSDueTo.from_headers(res.headers),
            )

        try:
            error_json = res.json()
        except json.JSONDecodeError:
            raise SDKInternalError(
                f"Unexpected error response with status code {res.status_code}: {res.text}"
            )

        if error_instance := deserialize_error(error_json, req.throwable_errors):
            raise error_instance
        elif res.status_code == 400:
            raise BadRequestError(error_json)
        elif res.status_code == 401:
            raise UnauthorizedError(error_json)
        elif res.status_code == 403:
            raise PermissionDeniedError(error_json)
        elif res.status_code == 404:
            raise NotFoundError(error_json)
        elif res.status_code == 409:
            raise ConflictError(error_json)
        elif res.status_code == 413:
            raise RequestEntityTooLargeError(error_json)
        elif res.status_code == 422:
            raise UnprocessableEntityError(error_json)
        elif 500 <= res.status_code <= 599:
            raise InternalServerError(error_json)
        else:
            raise PalantirRPCException(error_json)

    class _BaseModelJSONEncoder(json.JSONEncoder):
        """Custom JSON encoder for handling Pydantic BaseModel objects and collections."""

        def default(self, o):
            if isinstance(o, pydantic.BaseModel):
                return o.model_dump(exclude_none=True, by_alias=True)
            elif isinstance(o, datetime):
                # Convert datetime to ISO 8601 format string with UTC timezone
                if o.tzinfo is None:
                    o = o.replace(tzinfo=timezone.utc)
                return o.astimezone(timezone.utc).isoformat()
            return super().default(o)

    def _serialize(self, value: Any) -> bytes | None:
        """
        Serialize the data passed in to JSON bytes.

        This method properly handles:
        - bytes (returned as-is)
        - None (returned as None)
        - Pydantic BaseModel objects (serialized with exclude_none and by_alias)
        - Lists/dictionaries containing BaseModel objects at any nesting level
        - datetime objects (serialized to ISO 8601 format strings)
        - Any other JSON serializable value
        """
        if isinstance(value, bytes):
            return value
        elif value is None:
            return None
        else:
            # Use custom encoder to handle BaseModel objects at any level of nesting
            return json.dumps(value, cls=self._BaseModelJSONEncoder).encode()

    def _get_response_mode(self, request_info: RequestInfo) -> ResponseMode:
        return request_info.response_mode if request_info.response_mode is not None else "DECODED"


class ApiMiddleware(ABC):
    @abstractmethod
    def call_api(
        self,
        request_info: RequestInfo,
        next_call: Callable[[RequestInfo], Any],
    ) -> Any: ...


def apply_middleware(
    middleware: list[ApiMiddleware],
    next_call: Callable[[RequestInfo], Any],
) -> Callable[[RequestInfo], Any]:
    return functools.reduce(
        lambda next_fn, mw: lambda req: mw.call_api(req, next_fn),
        reversed(middleware),
        lambda req: next_call(req),
    )


# https://datatracker.ietf.org/doc/html/rfc7231#section-4.2.2
_IDEMPOTENT_METHODS = ("GET", "HEAD", "OPTIONS", "PUT", "DELETE")


class RetryingMiddleware(ApiMiddleware):
    """Middleware that implements automatic retry logic with exponential backoff."""

    def __init__(
        self,
        max_retries: int | None = None,
        propagate_qos: Literal["AUTOMATIC_RETRY", "PROPAGATE_429_AND_503_TO_CALLER"] | None = None,
        backoff_slot_size_ms: int | None = None,
        random: Random | None = None,
    ):
        self._max_retries = max_retries or 4
        self._propagate_qos = propagate_qos or "AUTOMATIC_RETRY"
        self._backoff_slot_size_ms = backoff_slot_size_ms or 250
        self._random = random or SystemRandom()

    def call_api(
        self,
        request_info: RequestInfo,
        next_call: Callable[[RequestInfo], Any],
    ) -> Any:
        @retry(
            stop_max_attempt_number=self._max_retries,
            retry_on_exception=functools.partial(self._is_retryable, request_info),
            wait_func=self._get_backoff_ms,
        )
        def call_api_retrying() -> Any:
            return next_call(request_info)

        return call_api_retrying()

    def _is_retryable(self, request_info: RequestInfo, exception: Exception) -> bool:
        """
        Determine if an exception should trigger a retry.

        Like dialogue client, retries connection failures and retryable QoS responses but not read or write timeouts,
        except that a connection failure after the server received the request is only retried for idempotent methods:
        https://github.com/palantir/dialogue/blob/ae875833ad3b6e7a1d6786b77a853a114f73ffee/dialogue-core/src/main/java/com/palantir/dialogue/core/RetryingChannel.java#L383
        https://github.com/palantir/dialogue/blob/ae875833ad3b6e7a1d6786b77a853a114f73ffee/dialogue-core/src/main/java/com/palantir/dialogue/core/RetryingChannel.java#L394
        """
        if isinstance(exception, ConnectionClosedError):
            return request_info.method in _IDEMPOTENT_METHODS
        if isinstance(exception, ConnectionError):
            return True
        if self._propagate_qos == "AUTOMATIC_RETRY" and isinstance(
            exception, (RateLimitError, ServiceUnavailable)
        ):
            return exception.retry_hint != QoSRetryHint.DO_NOT_RETRY
        return False

    def _get_backoff_ms(
        self, previous_attempt_number: int, _delay_since_first_attempt_ms: int
    ) -> int:
        """
        Calculate backoff delay in milliseconds using exponential backoff with jitter.

        Formula matches dialogue client behavior:
        https://github.com/palantir/dialogue/blob/ae875833ad3b6e7a1d6786b77a853a114f73ffee/dialogue-core/src/main/java/com/palantir/dialogue/core/RetryingChannel.java#L380
        """
        return self._backoff_slot_size_ms * round(
            (2**previous_attempt_number) * self._random.random()
        )


class AsyncRetryingMiddleware(RetryingMiddleware):
    """Middleware that applies the retry logic of RetryingMiddleware to requests that return an awaitable."""

    async def call_api(
        self,
        request_info: RequestInfo,
        next_call: Callable[[RequestInfo], Any],
    ) -> Any:
        for attempt_number in range(1, self._max_retries):
            try:
                return await next_call(request_info)
            except Exception as e:
                if not self._is_retryable(request_info, e):
                    raise
            await anyio.sleep(self._get_backoff_ms(attempt_number, 0) / 1000)
        return await next_call(request_info)


class ApiClient(BaseApiClient):
    def __init__(
        self,
        auth: Auth,
        hostname: str | HostnameSupplier,
        config: Config | None = None,
    ):
        super().__init__(auth, hostname, config)
        self._session = HttpClient(config)
        self._middleware: list[ApiMiddleware] = [
            RetryingMiddleware(
                max_retries=config.max_retries if config else None,
                propagate_qos=config.propagate_qos if config else None,
                backoff_slot_size_ms=config.backoff_slot_size_ms if config else None,
            ),
        ]

    def call_api(self, request_info: RequestInfo) -> Any:
        """Makes the HTTP request (synchronous)"""
        # Wrap the actual call in the middleware chain
        return apply_middleware(self._middleware, self._call_api)(request_info)

    def _call_api(self, request_info: RequestInfo) -> Any:
        response_mode = self._get_response_mode(request_info)

        if response_mode == "ITERATOR":
            # Extract the initial page_token from query_params if provided by the user
            initial_page_token = cast(str | None, request_info.query_params.get("pageToken"))

            def fetch_page(
                page_size: int | None,
                next_page_token: str | None,
            ) -> tuple[str | None, list[Any]]:
                result = self.call_api(
                    request_info.update(
                        # pageSize will already be present in the query params dictionary
                        query_params={"pageToken": next_page_token},
                        # We want the response to be decoded for us
                        # If we don't do this, it will cause an infinite loop
                        response_mode="DECODED",
                    ),
                )

                return result.next_page_token, result.data or []

            return ResourceIterator(paged_func=fetch_page, page_token=initial_page_token)

        with error_handling():

            def make_request(token: Token):
                request = self._session.build_request(
                    method=request_info.method,
                    url=self._create_url(request_info),
                    params=self._process_query_parameters(request_info.query_params),
                    content=self._serialize(request_info.body),
                    headers=self._create_headers(request_info, token),
                    timeout=self._get_timeout(request_info),
                )

                with redirect_error_handling(request):
                    return self._session.send(
                        request=request,
                        stream=response_mode in _STREAMED_RESPONSE_MODES,
                    )

            res = self._auth.execute_with_token(make_request)

        self._check_for_errors(request_info, res)
        api_response: ApiResponse[Any] = ApiResponse(request_info, res)

        if response_mode == "STREAMING":
            return StreamingContextManager(request_info, api_response)
        elif response_mode == "SSE":
            from foundry_sdk._core.sse import SseContextManager

            return SseContextManager(request_info, api_response)
        elif response_mode == "ARROW_TABLE":
            if res.content == b"":
                return None
            else:
                return ArrowTableResponse(res.content)
        elif response_mode == "PARQUET_TABLE":
            if res.content == b"":
                return None
            else:
                return ParquetTableResponse(res.content)
        elif response_mode == "RAW":
            return api_response
        else:
            return api_response.decode()

    def _check_for_errors(self, request_info: RequestInfo, res: httpx.Response):
        if 200 <= res.status_code <= 299:
            return

        # If the user is streaming back the response, we need to make sure we
        # wait for the entire response to be streamed back before we can access
        # the content. If we don't do this, accessing "text" or calling ".json()"
        # will raise an exception.
        if request_info.response_mode in _STREAMED_RESPONSE_MODES:
            res.read()

        self._handle_error(request_info, res)


class AsyncApiClient(BaseApiClient):
    def __init__(
        self,
        auth: Auth,
        hostname: str | HostnameSupplier,
        config: Config | None = None,
    ):
        super().__init__(auth, hostname, config)
        self._client = AsyncHttpClient(config)
        self._middleware: list[ApiMiddleware] = [
            AsyncRetryingMiddleware(
                max_retries=config.max_retries if config else None,
                propagate_qos=config.propagate_qos if config else None,
                backoff_slot_size_ms=config.backoff_slot_size_ms if config else None,
            ),
        ]

    def call_api(self, request_info: RequestInfo) -> Any:
        """Makes the HTTP request (asynchronous)"""
        response_mode = self._get_response_mode(request_info)

        if response_mode == "ITERATOR":
            # Extract the initial page_token from query_params if provided by the user
            initial_page_token = cast(str | None, request_info.query_params.get("pageToken"))

            async def fetch_page(
                page_size: int | None,
                next_page_token: str | None,
            ) -> tuple[str | None, list[Any]]:
                response = await self._async_call_api(
                    request_info.update(
                        # pageSize will already be present in the query params dictionary
                        query_params={"pageToken": next_page_token},
                    ),
                    response_mode="RAW",
                )
                result = response.decode()
                return result.next_page_token, result.data or []

            return AsyncResourceIterator(paged_func=fetch_page, page_token=initial_page_token)

        if response_mode == "STREAMING":
            return AsyncStreamingContextManager(
                request_info,
                self._async_call_api(request_info, response_mode="STREAMING"),
            )
        elif response_mode == "SSE":
            from foundry_sdk._core.sse import AsyncSseContextManager

            return AsyncSseContextManager(
                request_info,
                self._async_call_api(request_info, response_mode="SSE"),
            )
        else:
            return self._async_call_api(request_info, response_mode)

    def _async_call_api(
        self, request_info: RequestInfo, response_mode: ResponseMode
    ) -> Awaitable[Any]:
        # Middleware runs on each request when it is awaited, not in call_api, so retries can await the request.
        return apply_middleware(
            self._middleware, functools.partial(self._send, response_mode=response_mode)
        )(request_info)

    async def _send(self, request_info: RequestInfo, response_mode: ResponseMode) -> Any:
        with error_handling():

            async def make_request(token: Token):
                request = self._client.build_request(
                    method=request_info.method,
                    url=self._create_url(request_info),
                    params=self._process_query_parameters(request_info.query_params),
                    content=self._serialize(request_info.body),
                    headers=self._create_headers(request_info, token),
                    timeout=self._get_timeout(request_info),
                )

                with redirect_error_handling(request):
                    return await self._client.send(
                        request=request, stream=response_mode in _STREAMED_RESPONSE_MODES
                    )

            res = await self._auth.execute_with_token(make_request)

        await self._check_for_errors(request_info, res)
        api_response: AsyncApiResponse[Any] = AsyncApiResponse(request_info, res)

        if response_mode in ("RAW", *_STREAMED_RESPONSE_MODES):
            return api_response
        elif response_mode == "ARROW_TABLE":
            if res.content == b"":
                return None
            else:
                return ArrowTableResponse(res.content)
        elif response_mode == "PARQUET_TABLE":
            if res.content == b"":
                return None
            else:
                return ParquetTableResponse(res.content)
        else:
            return api_response.decode()

    async def _check_for_errors(self, request_info: RequestInfo, res: httpx.Response):
        if 200 <= res.status_code <= 299:
            return

        # If the user is streaming back the response, we need to make sure we
        # wait for the entire response to be streamed back before we can access
        # the content. If we don't do this, accessing "text" or calling ".json()"
        # will raise an exception.
        if request_info.response_mode in _STREAMED_RESPONSE_MODES:
            await res.aread()

        self._handle_error(request_info, res)
