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


from foundry_sdk._core import ApiResponse
from foundry_sdk._core import ArrowTableResponse
from foundry_sdk._core import AsyncApiResponse
from foundry_sdk._core import AsyncPageIterator
from foundry_sdk._core import AsyncResourceIterator
from foundry_sdk._core import Auth
from foundry_sdk._core import ConfidentialClientAuth
from foundry_sdk._core import Config
from foundry_sdk._core import PageIterator
from foundry_sdk._core import ParquetTableResponse
from foundry_sdk._core import PublicClientAuth
from foundry_sdk._core import ResourceIterator
from foundry_sdk._core import StreamedApiResponse
from foundry_sdk._core import StreamingContextManager
from foundry_sdk._core import TableResponse
from foundry_sdk._core import UserTokenAuth

# Context and environment variables
from foundry_sdk._core.context_and_environment_vars import ADDITIONAL_USER_AGENTS
from foundry_sdk._core.context_and_environment_vars import ATTRIBUTION_VAR
from foundry_sdk._core.context_and_environment_vars import HOSTNAME_ENV_VAR
from foundry_sdk._core.context_and_environment_vars import HOSTNAME_VAR
from foundry_sdk._core.context_and_environment_vars import SAMPLED_ENV_VAR
from foundry_sdk._core.context_and_environment_vars import SAMPLED_VAR
from foundry_sdk._core.context_and_environment_vars import SCENARIO_RID_VAR
from foundry_sdk._core.context_and_environment_vars import SPAN_ID_ENV_VAR
from foundry_sdk._core.context_and_environment_vars import SPAN_ID_VAR
from foundry_sdk._core.context_and_environment_vars import TOKEN_ENV_VAR
from foundry_sdk._core.context_and_environment_vars import TOKEN_VAR
from foundry_sdk._core.context_and_environment_vars import TRACE_ID_ENV_VAR
from foundry_sdk._core.context_and_environment_vars import TRACE_ID_VAR
from foundry_sdk._core.context_and_environment_vars import TRANSACTION_ID_VAR
from foundry_sdk._errors import ApiNotFoundError
from foundry_sdk._errors import BadRequestError
from foundry_sdk._errors import ConflictError
from foundry_sdk._errors import ConnectionClosedError
from foundry_sdk._errors import ConnectionError
from foundry_sdk._errors import ConnectTimeout
from foundry_sdk._errors import EnvironmentNotConfigured
from foundry_sdk._errors import InternalServerError
from foundry_sdk._errors import NotAuthenticated
from foundry_sdk._errors import NotFoundError
from foundry_sdk._errors import PalantirException
from foundry_sdk._errors import PalantirRPCException
from foundry_sdk._errors import PermissionDeniedError
from foundry_sdk._errors import ProxyError
from foundry_sdk._errors import RateLimitError
from foundry_sdk._errors import ReadTimeout
from foundry_sdk._errors import RequestEntityTooLargeError
from foundry_sdk._errors import SDKInternalError
from foundry_sdk._errors import ServiceUnavailable
from foundry_sdk._errors import StreamConsumedError
from foundry_sdk._errors import TimeoutError
from foundry_sdk._errors import UnauthorizedError
from foundry_sdk._errors import UnprocessableEntityError
from foundry_sdk._errors import WriteTimeout

# The OpenAPI document version from the spec information
# See https://swagger.io/specification/#info-object
# The SDK version
from foundry_sdk._version import __openapi_document_version__
from foundry_sdk._version import __version__
from foundry_sdk.v2 import AsyncFoundryClient
from foundry_sdk.v2 import FoundryClient

# The OpenAPI specification version
# See https://swagger.io/specification/#versions


__all__ = [
    "__version__",
    "__openapi_document_version__",
    "Auth",
    "ConfidentialClientAuth",
    "PublicClientAuth",
    "UserTokenAuth",
    "Config",
    "ADDITIONAL_USER_AGENTS",
    "ATTRIBUTION_VAR",
    "HOSTNAME_VAR",
    "HOSTNAME_ENV_VAR",
    "SAMPLED_ENV_VAR",
    "SAMPLED_VAR",
    "SCENARIO_RID_VAR",
    "SPAN_ID_ENV_VAR",
    "SPAN_ID_VAR",
    "TOKEN_VAR",
    "TOKEN_ENV_VAR",
    "TRACE_ID_ENV_VAR",
    "TRACE_ID_VAR",
    "TRANSACTION_ID_VAR",
    "PalantirException",
    "EnvironmentNotConfigured",
    "NotAuthenticated",
    "ConnectionError",
    "ProxyError",
    "ConnectionClosedError",
    "PalantirRPCException",
    "BadRequestError",
    "UnauthorizedError",
    "PermissionDeniedError",
    "NotFoundError",
    "UnprocessableEntityError",
    "RateLimitError",
    "ServiceUnavailable",
    "RequestEntityTooLargeError",
    "ConflictError",
    "InternalServerError",
    "SDKInternalError",
    "StreamConsumedError",
    "ConnectTimeout",
    "ReadTimeout",
    "WriteTimeout",
    "TimeoutError",
    "ApiNotFoundError",
    "FoundryClient",
    "AsyncFoundryClient",
    "ResourceIterator",
    "AsyncResourceIterator",
    "PageIterator",
    "AsyncPageIterator",
]
