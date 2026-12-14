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
from foundry_sdk.v2.models import models as models_models


class ModelStudioCheckpointClient:
    """
    The API client for the ModelStudioCheckpoint Resource.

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

        self.with_streaming_response = _ModelStudioCheckpointClientStreaming(self)
        self.with_raw_response = _ModelStudioCheckpointClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def list(
        self,
        *,
        job_rid: core_models.JobRid,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> core.ResourceIterator[models_models.ModelStudioCheckpoint]:
        """
        Lists the checkpoints you can view for the specified run, ordered by descending training progress. Omit `pageSize` or set it to `0` to request up to 100 checkpoints. Values above 100 are capped at 100. Negative values return `InvalidPageSize`.


        Required scopes: [api:models-read]

        :param job_rid: The jobRid returned by the Model Studio run.
        :type job_rid: JobRid
        :param page_size: The page size to use for the endpoint.
        :type page_size: Optional[PageSize]
        :param page_token: The page token indicates where to start paging. This should be omitted from the first page's request. To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response and use it to populate the `pageToken` field of the next request.
        :type page_token: Optional[PageToken]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: core.ResourceIterator[models_models.ModelStudioCheckpoint]
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/models/modelStudioCheckpoints",
                query_params={
                    "jobRid": job_rid,
                    "pageSize": page_size,
                    "pageToken": page_token,
                    "preview": preview,
                },
                path_params={},
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=models_models.ListModelStudioCheckpointsResponse,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode", "ITERATOR"),
            ),
        )


class _ModelStudioCheckpointClientRaw:
    def __init__(self, client: ModelStudioCheckpointClient) -> None:
        def list(_: models_models.ListModelStudioCheckpointsResponse): ...

        self.list = core.with_raw_response(list, client.list)


class _ModelStudioCheckpointClientStreaming:
    def __init__(self, client: ModelStudioCheckpointClient) -> None:
        def list(_: models_models.ListModelStudioCheckpointsResponse): ...

        self.list = core.with_streaming_response(list, client.list)


class AsyncModelStudioCheckpointClient:
    """
    The API client for the ModelStudioCheckpoint Resource.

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

        self.with_streaming_response = _AsyncModelStudioCheckpointClientStreaming(self)
        self.with_raw_response = _AsyncModelStudioCheckpointClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def list(
        self,
        *,
        job_rid: core_models.JobRid,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> core.AsyncResourceIterator[models_models.ModelStudioCheckpoint]:
        """
        Lists the checkpoints you can view for the specified run, ordered by descending training progress. Omit `pageSize` or set it to `0` to request up to 100 checkpoints. Values above 100 are capped at 100. Negative values return `InvalidPageSize`.


        Required scopes: [api:models-read]

        :param job_rid: The jobRid returned by the Model Studio run.
        :type job_rid: JobRid
        :param page_size: The page size to use for the endpoint.
        :type page_size: Optional[PageSize]
        :param page_token: The page token indicates where to start paging. This should be omitted from the first page's request. To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response and use it to populate the `pageToken` field of the next request.
        :type page_token: Optional[PageToken]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: core.AsyncResourceIterator[models_models.ModelStudioCheckpoint]
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/models/modelStudioCheckpoints",
                query_params={
                    "jobRid": job_rid,
                    "pageSize": page_size,
                    "pageToken": page_token,
                    "preview": preview,
                },
                path_params={},
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=models_models.ListModelStudioCheckpointsResponse,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode", "ITERATOR"),
            ),
        )


class _AsyncModelStudioCheckpointClientRaw:
    def __init__(self, client: AsyncModelStudioCheckpointClient) -> None:
        def list(_: models_models.ListModelStudioCheckpointsResponse): ...

        self.list = core.async_with_raw_response(list, client.list)


class _AsyncModelStudioCheckpointClientStreaming:
    def __init__(self, client: AsyncModelStudioCheckpointClient) -> None:
        def list(_: models_models.ListModelStudioCheckpointsResponse): ...

        self.list = core.async_with_streaming_response(list, client.list)
