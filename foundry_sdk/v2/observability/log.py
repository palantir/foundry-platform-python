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


import typing

import pydantic
import typing_extensions

from foundry_sdk import _core as core
from foundry_sdk import _errors as errors
from foundry_sdk.v2.core import models as core_models
from foundry_sdk.v2.filesystem import models as filesystem_models
from foundry_sdk.v2.observability import errors as observability_errors
from foundry_sdk.v2.observability import models as observability_models


class LogClient:
    """
    The API client for the Log Resource.

    :param auth: Your auth configuration.
    :param hostname: The hostname supplier for resolving base URLs.
    :param config: Optionally specify the configuration for the HTTP session.
    """

    def __init__(
        self,
        auth: core.Auth,
        hostname: typing.Union[str, core.HostnameSupplier],
        config: typing.Optional[core.Config] = None,
    ):
        self._auth = auth
        if isinstance(hostname, core.HostnameSupplier):
            self._hostname_supplier = hostname
        else:
            self._hostname_supplier = core.create_hostname_supplier(hostname, config)
        self._hostname = self._hostname_supplier.get_hostname()
        self._config = config
        self._api_client = core.ApiClient(
            auth=auth, hostname=self._hostname_supplier, config=config
        )

        self.with_streaming_response = _LogClientStreaming(self)
        self.with_raw_response = _LogClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def search(
        self,
        *,
        trace_owning_rid: filesystem_models.ResourceRid,
        end_time: typing.Optional[core.AwareDatetime] = None,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        start_time: typing.Optional[core.AwareDatetime] = None,
        where: typing.Optional[observability_models.LogFilter] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> observability_models.SearchLogsResponse:
        """
        Search logs across multiple resources. Returns log lines in the internal format,
        matching the optional filter, in chronological order. Default sort order is
        time ascending (oldest first). Maximum page size is 100.

        If neither `startTime` nor `endTime` is specified, log entries from the last 24
        hours are returned.

        Scoping by `traceOwningRid` may be relaxed in a future release.


        Required scopes: [api:observability-read]

        :param trace_owning_rid: The RID of the resource that owns the trace context to search within.
        :type trace_owning_rid: ResourceRid
        :param end_time: Return log entries emitted before this time (exclusive). Defaults to now.
        :type end_time: Optional[datetime]
        :param page_size: The maximum number of log entries to return per page. Maximum value is 100.
        :type page_size: Optional[PageSize]
        :param page_token: A token to retrieve the next page of results from a previous request.
        :type page_token: Optional[PageToken]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param start_time: Return log entries emitted at or after this time. Defaults to 24 hours ago.
        :type start_time: Optional[datetime]
        :param where: Optional filter to narrow the log search results. Supports filtering by log level, resource, log line content, and boolean combinations (and/or/not).
        :type where: Optional[LogFilter]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: observability_models.SearchLogsResponse

        :raises GlobalSearchDisabled: Global log search is not available in this environment. A `traceOwningRid` must be provided when searching logs.
        :raises InvalidSearchLogsFilter: The provided log search filter is invalid.
        :raises SearchLogsPermissionDenied: Could not search the Log.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/observability/logs/search",
                query_params={
                    "preview": preview,
                },
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=observability_models.SearchLogsRequest(
                    trace_owning_rid=trace_owning_rid,
                    start_time=start_time,
                    end_time=end_time,
                    where=where,
                    page_size=page_size,
                    page_token=page_token,
                ),
                response_type=observability_models.SearchLogsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "GlobalSearchDisabled": observability_errors.GlobalSearchDisabled,
                    "InvalidSearchLogsFilter": observability_errors.InvalidSearchLogsFilter,
                    "SearchLogsPermissionDenied": observability_errors.SearchLogsPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _LogClientRaw:
    def __init__(self, client: LogClient) -> None:
        def search(_: observability_models.SearchLogsResponse): ...

        self.search = core.with_raw_response(search, client.search)


class _LogClientStreaming:
    def __init__(self, client: LogClient) -> None:
        def search(_: observability_models.SearchLogsResponse): ...

        self.search = core.with_streaming_response(search, client.search)


class AsyncLogClient:
    """
    The API client for the Log Resource.

    :param auth: Your auth configuration.
    :param hostname: The hostname supplier for resolving base URLs.
    :param config: Optionally specify the configuration for the HTTP session.
    """

    def __init__(
        self,
        auth: core.Auth,
        hostname: typing.Union[str, core.HostnameSupplier],
        config: typing.Optional[core.Config] = None,
    ):
        self._auth = auth
        if isinstance(hostname, core.HostnameSupplier):
            self._hostname_supplier = hostname
        else:
            self._hostname_supplier = core.create_hostname_supplier(hostname, config)
        self._hostname = self._hostname_supplier.get_hostname()
        self._config = config
        self._api_client = core.AsyncApiClient(
            auth=auth, hostname=self._hostname_supplier, config=config
        )

        self.with_streaming_response = _AsyncLogClientStreaming(self)
        self.with_raw_response = _AsyncLogClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def search(
        self,
        *,
        trace_owning_rid: filesystem_models.ResourceRid,
        end_time: typing.Optional[core.AwareDatetime] = None,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        start_time: typing.Optional[core.AwareDatetime] = None,
        where: typing.Optional[observability_models.LogFilter] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[observability_models.SearchLogsResponse]:
        """
        Search logs across multiple resources. Returns log lines in the internal format,
        matching the optional filter, in chronological order. Default sort order is
        time ascending (oldest first). Maximum page size is 100.

        If neither `startTime` nor `endTime` is specified, log entries from the last 24
        hours are returned.

        Scoping by `traceOwningRid` may be relaxed in a future release.


        Required scopes: [api:observability-read]

        :param trace_owning_rid: The RID of the resource that owns the trace context to search within.
        :type trace_owning_rid: ResourceRid
        :param end_time: Return log entries emitted before this time (exclusive). Defaults to now.
        :type end_time: Optional[datetime]
        :param page_size: The maximum number of log entries to return per page. Maximum value is 100.
        :type page_size: Optional[PageSize]
        :param page_token: A token to retrieve the next page of results from a previous request.
        :type page_token: Optional[PageToken]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param start_time: Return log entries emitted at or after this time. Defaults to 24 hours ago.
        :type start_time: Optional[datetime]
        :param where: Optional filter to narrow the log search results. Supports filtering by log level, resource, log line content, and boolean combinations (and/or/not).
        :type where: Optional[LogFilter]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[observability_models.SearchLogsResponse]

        :raises GlobalSearchDisabled: Global log search is not available in this environment. A `traceOwningRid` must be provided when searching logs.
        :raises InvalidSearchLogsFilter: The provided log search filter is invalid.
        :raises SearchLogsPermissionDenied: Could not search the Log.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/observability/logs/search",
                query_params={
                    "preview": preview,
                },
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=observability_models.SearchLogsRequest(
                    trace_owning_rid=trace_owning_rid,
                    start_time=start_time,
                    end_time=end_time,
                    where=where,
                    page_size=page_size,
                    page_token=page_token,
                ),
                response_type=observability_models.SearchLogsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "GlobalSearchDisabled": observability_errors.GlobalSearchDisabled,
                    "InvalidSearchLogsFilter": observability_errors.InvalidSearchLogsFilter,
                    "SearchLogsPermissionDenied": observability_errors.SearchLogsPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _AsyncLogClientRaw:
    def __init__(self, client: AsyncLogClient) -> None:
        def search(_: observability_models.SearchLogsResponse): ...

        self.search = core.async_with_raw_response(search, client.search)


class _AsyncLogClientStreaming:
    def __init__(self, client: AsyncLogClient) -> None:
        def search(_: observability_models.SearchLogsResponse): ...

        self.search = core.async_with_streaming_response(search, client.search)
