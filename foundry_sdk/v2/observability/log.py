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
from foundry_sdk.v2.core import errors as core_errors
from foundry_sdk.v2.core import models as core_models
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
        scope: observability_models.LogSearchScope,
        end_time: typing.Optional[core.AwareDatetime] = None,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        sort_order: typing.Optional[observability_models.LogSortOrder] = None,
        start_time: typing.Optional[core.AwareDatetime] = None,
        where: typing.Optional[observability_models.LogFilter] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> observability_models.SearchLogsResponse:
        """
        Search logs across a non-empty resource or project scope, optionally narrowed by a
        `where` filter. Matching logs are sorted by time; the default sort order is
        `TIME_DESC`. The default and maximum page size is 25.

        If neither `startTime` nor `endTime` is specified, log entries from the last 24
        hours are returned. A search returns at most 250 logs. The response indicates when
        additional matching logs were truncated.


        Required scopes: [api:observability-read]

        :param scope: Non-empty resource or project scope to search.
        :type scope: LogSearchScope
        :param end_time: Return log entries emitted before this time (exclusive). Defaults to now.
        :type end_time: Optional[datetime]
        :param page_size: The maximum number of log entries to return per page. Defaults to 25 and cannot exceed 25.
        :type page_size: Optional[PageSize]
        :param page_token: A token to retrieve the next page of results from a previous request.
        :type page_token: Optional[PageToken]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param sort_order: Sort order for matching logs. Defaults to `TIME_DESC`.
        :type sort_order: Optional[LogSortOrder]
        :param start_time: Return log entries emitted at or after this time. Defaults to 24 hours before `endTime`.
        :type start_time: Optional[datetime]
        :param where: Optional filter to narrow results. Use `and` to require multiple clauses.
        :type where: Optional[LogFilter]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: observability_models.SearchLogsResponse

        :raises GlobalSearchLogsUnavailable: Global log search is not available in this environment.
        :raises InvalidPageSize: The provided page size was zero or negative. Page sizes must be greater than zero.
        :raises InvalidPageToken: The provided page token is invalid.
        :raises SearchLogsFailed: The log search could not be completed because of an internal search failure.
        :raises SearchLogsInvalidFilter: The provided log search filter is invalid.
        :raises SearchLogsInvalidScope: The provided log search scope is empty, unsupported, or otherwise invalid.
        :raises SearchLogsInvalidTimeRange: The log search start time must be before the end time.
        :raises SearchLogsPermissionDenied: Could not search the Log.
        :raises SearchLogsQueryTooBroad: The search scope resolved to too many trace-owning resources. Narrow the resource or project scope and retry.
        :raises SearchLogsResultTooLarge: The log search result exceeded the backend byte limit. Narrow the query and retry.
        :raises SearchLogsTimedOut: The log search did not complete before the request deadline.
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
                    scope=scope,
                    start_time=start_time,
                    end_time=end_time,
                    where=where,
                    sort_order=sort_order,
                    page_size=page_size,
                    page_token=page_token,
                ),
                response_type=observability_models.SearchLogsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "GlobalSearchLogsUnavailable": observability_errors.GlobalSearchLogsUnavailable,
                    "InvalidPageSize": core_errors.InvalidPageSize,
                    "InvalidPageToken": core_errors.InvalidPageToken,
                    "SearchLogsFailed": observability_errors.SearchLogsFailed,
                    "SearchLogsInvalidFilter": observability_errors.SearchLogsInvalidFilter,
                    "SearchLogsInvalidScope": observability_errors.SearchLogsInvalidScope,
                    "SearchLogsInvalidTimeRange": observability_errors.SearchLogsInvalidTimeRange,
                    "SearchLogsPermissionDenied": observability_errors.SearchLogsPermissionDenied,
                    "SearchLogsQueryTooBroad": observability_errors.SearchLogsQueryTooBroad,
                    "SearchLogsResultTooLarge": observability_errors.SearchLogsResultTooLarge,
                    "SearchLogsTimedOut": observability_errors.SearchLogsTimedOut,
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
        scope: observability_models.LogSearchScope,
        end_time: typing.Optional[core.AwareDatetime] = None,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        sort_order: typing.Optional[observability_models.LogSortOrder] = None,
        start_time: typing.Optional[core.AwareDatetime] = None,
        where: typing.Optional[observability_models.LogFilter] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[observability_models.SearchLogsResponse]:
        """
        Search logs across a non-empty resource or project scope, optionally narrowed by a
        `where` filter. Matching logs are sorted by time; the default sort order is
        `TIME_DESC`. The default and maximum page size is 25.

        If neither `startTime` nor `endTime` is specified, log entries from the last 24
        hours are returned. A search returns at most 250 logs. The response indicates when
        additional matching logs were truncated.


        Required scopes: [api:observability-read]

        :param scope: Non-empty resource or project scope to search.
        :type scope: LogSearchScope
        :param end_time: Return log entries emitted before this time (exclusive). Defaults to now.
        :type end_time: Optional[datetime]
        :param page_size: The maximum number of log entries to return per page. Defaults to 25 and cannot exceed 25.
        :type page_size: Optional[PageSize]
        :param page_token: A token to retrieve the next page of results from a previous request.
        :type page_token: Optional[PageToken]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param sort_order: Sort order for matching logs. Defaults to `TIME_DESC`.
        :type sort_order: Optional[LogSortOrder]
        :param start_time: Return log entries emitted at or after this time. Defaults to 24 hours before `endTime`.
        :type start_time: Optional[datetime]
        :param where: Optional filter to narrow results. Use `and` to require multiple clauses.
        :type where: Optional[LogFilter]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[observability_models.SearchLogsResponse]

        :raises GlobalSearchLogsUnavailable: Global log search is not available in this environment.
        :raises InvalidPageSize: The provided page size was zero or negative. Page sizes must be greater than zero.
        :raises InvalidPageToken: The provided page token is invalid.
        :raises SearchLogsFailed: The log search could not be completed because of an internal search failure.
        :raises SearchLogsInvalidFilter: The provided log search filter is invalid.
        :raises SearchLogsInvalidScope: The provided log search scope is empty, unsupported, or otherwise invalid.
        :raises SearchLogsInvalidTimeRange: The log search start time must be before the end time.
        :raises SearchLogsPermissionDenied: Could not search the Log.
        :raises SearchLogsQueryTooBroad: The search scope resolved to too many trace-owning resources. Narrow the resource or project scope and retry.
        :raises SearchLogsResultTooLarge: The log search result exceeded the backend byte limit. Narrow the query and retry.
        :raises SearchLogsTimedOut: The log search did not complete before the request deadline.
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
                    scope=scope,
                    start_time=start_time,
                    end_time=end_time,
                    where=where,
                    sort_order=sort_order,
                    page_size=page_size,
                    page_token=page_token,
                ),
                response_type=observability_models.SearchLogsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "GlobalSearchLogsUnavailable": observability_errors.GlobalSearchLogsUnavailable,
                    "InvalidPageSize": core_errors.InvalidPageSize,
                    "InvalidPageToken": core_errors.InvalidPageToken,
                    "SearchLogsFailed": observability_errors.SearchLogsFailed,
                    "SearchLogsInvalidFilter": observability_errors.SearchLogsInvalidFilter,
                    "SearchLogsInvalidScope": observability_errors.SearchLogsInvalidScope,
                    "SearchLogsInvalidTimeRange": observability_errors.SearchLogsInvalidTimeRange,
                    "SearchLogsPermissionDenied": observability_errors.SearchLogsPermissionDenied,
                    "SearchLogsQueryTooBroad": observability_errors.SearchLogsQueryTooBroad,
                    "SearchLogsResultTooLarge": observability_errors.SearchLogsResultTooLarge,
                    "SearchLogsTimedOut": observability_errors.SearchLogsTimedOut,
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
