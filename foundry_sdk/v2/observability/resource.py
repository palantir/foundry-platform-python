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
from foundry_sdk.v2.filesystem import errors as filesystem_errors
from foundry_sdk.v2.filesystem import models as filesystem_models
from foundry_sdk.v2.observability import errors as observability_errors
from foundry_sdk.v2.observability import models as observability_models


class ResourceClient:
    """
    The API client for the Resource Resource.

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

        self.with_streaming_response = _ResourceClientStreaming(self)
        self.with_raw_response = _ResourceClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def list_executions(
        self,
        resource_rid: filesystem_models.ResourceRid,
        *,
        end_time: typing.Optional[core.AwareDatetime] = None,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        start_time: typing.Optional[core.AwareDatetime] = None,
        where: typing.Optional[observability_models.ExecutionFilter] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> observability_models.ListExecutionsResponse:
        """
        List recent executions (function runs, automation runs, etc.) for a given resource.
        Returns execution summaries ordered by most recent first.
        Only completed executions are included in the results.

        If neither `startTime` nor `endTime` is specified, executions from the last 24 hours
        are returned.


        Required scopes: [api:observability-read]

        :param resource_rid: The Resource Identifier (RID) of the Foundry resource.
        :type resource_rid: ResourceRid
        :param end_time: Return executions that started before this time (exclusive). Defaults to now.
        :type end_time: Optional[datetime]
        :param page_size: The maximum number of executions to return per page. Maximum value is 100.
        :type page_size: Optional[PageSize]
        :param page_token: A token to retrieve the next page of results from a previous request.
        :type page_token: Optional[PageToken]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param start_time: Return executions that started at or after this time. Defaults to 24 hours ago.
        :type start_time: Optional[datetime]
        :param where: Optional filter to narrow the execution results.
        :type where: Optional[ExecutionFilter]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: observability_models.ListExecutionsResponse

        :raises InvalidExecutionFilter: The provided execution filter is invalid. This may be due to missing required fields or other malformed filter parameters.
        :raises ListExecutionsPermissionDenied: The provided token does not have permission to list executions for this resource.
        :raises ListExecutionsResourcePermissionDenied: Could not listExecutions the Resource.
        :raises ResourceNotFound: The given Resource could not be found.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/observability/resources/{resourceRid}/listExecutions",
                query_params={
                    "preview": preview,
                },
                path_params={
                    "resourceRid": resource_rid,
                },
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=observability_models.ListExecutionsResourceRequest(
                    start_time=start_time,
                    end_time=end_time,
                    where=where,
                    page_size=page_size,
                    page_token=page_token,
                ),
                response_type=observability_models.ListExecutionsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "InvalidExecutionFilter": observability_errors.InvalidExecutionFilter,
                    "ListExecutionsPermissionDenied": observability_errors.ListExecutionsPermissionDenied,
                    "ListExecutionsResourcePermissionDenied": observability_errors.ListExecutionsResourcePermissionDenied,
                    "ResourceNotFound": filesystem_errors.ResourceNotFound,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _ResourceClientRaw:
    def __init__(self, client: ResourceClient) -> None:
        def list_executions(_: observability_models.ListExecutionsResponse): ...

        self.list_executions = core.with_raw_response(list_executions, client.list_executions)


class _ResourceClientStreaming:
    def __init__(self, client: ResourceClient) -> None:
        def list_executions(_: observability_models.ListExecutionsResponse): ...

        self.list_executions = core.with_streaming_response(list_executions, client.list_executions)


class AsyncResourceClient:
    """
    The API client for the Resource Resource.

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

        self.with_streaming_response = _AsyncResourceClientStreaming(self)
        self.with_raw_response = _AsyncResourceClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def list_executions(
        self,
        resource_rid: filesystem_models.ResourceRid,
        *,
        end_time: typing.Optional[core.AwareDatetime] = None,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        start_time: typing.Optional[core.AwareDatetime] = None,
        where: typing.Optional[observability_models.ExecutionFilter] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[observability_models.ListExecutionsResponse]:
        """
        List recent executions (function runs, automation runs, etc.) for a given resource.
        Returns execution summaries ordered by most recent first.
        Only completed executions are included in the results.

        If neither `startTime` nor `endTime` is specified, executions from the last 24 hours
        are returned.


        Required scopes: [api:observability-read]

        :param resource_rid: The Resource Identifier (RID) of the Foundry resource.
        :type resource_rid: ResourceRid
        :param end_time: Return executions that started before this time (exclusive). Defaults to now.
        :type end_time: Optional[datetime]
        :param page_size: The maximum number of executions to return per page. Maximum value is 100.
        :type page_size: Optional[PageSize]
        :param page_token: A token to retrieve the next page of results from a previous request.
        :type page_token: Optional[PageToken]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param start_time: Return executions that started at or after this time. Defaults to 24 hours ago.
        :type start_time: Optional[datetime]
        :param where: Optional filter to narrow the execution results.
        :type where: Optional[ExecutionFilter]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[observability_models.ListExecutionsResponse]

        :raises InvalidExecutionFilter: The provided execution filter is invalid. This may be due to missing required fields or other malformed filter parameters.
        :raises ListExecutionsPermissionDenied: The provided token does not have permission to list executions for this resource.
        :raises ListExecutionsResourcePermissionDenied: Could not listExecutions the Resource.
        :raises ResourceNotFound: The given Resource could not be found.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/observability/resources/{resourceRid}/listExecutions",
                query_params={
                    "preview": preview,
                },
                path_params={
                    "resourceRid": resource_rid,
                },
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=observability_models.ListExecutionsResourceRequest(
                    start_time=start_time,
                    end_time=end_time,
                    where=where,
                    page_size=page_size,
                    page_token=page_token,
                ),
                response_type=observability_models.ListExecutionsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "InvalidExecutionFilter": observability_errors.InvalidExecutionFilter,
                    "ListExecutionsPermissionDenied": observability_errors.ListExecutionsPermissionDenied,
                    "ListExecutionsResourcePermissionDenied": observability_errors.ListExecutionsResourcePermissionDenied,
                    "ResourceNotFound": filesystem_errors.ResourceNotFound,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _AsyncResourceClientRaw:
    def __init__(self, client: AsyncResourceClient) -> None:
        def list_executions(_: observability_models.ListExecutionsResponse): ...

        self.list_executions = core.async_with_raw_response(list_executions, client.list_executions)


class _AsyncResourceClientStreaming:
    def __init__(self, client: AsyncResourceClient) -> None:
        def list_executions(_: observability_models.ListExecutionsResponse): ...

        self.list_executions = core.async_with_streaming_response(
            list_executions, client.list_executions
        )
