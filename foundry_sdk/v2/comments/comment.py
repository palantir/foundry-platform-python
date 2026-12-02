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
from foundry_sdk.v2.comments import errors as comments_errors
from foundry_sdk.v2.comments import models as comments_models
from foundry_sdk.v2.core import models as core_models


class CommentClient:
    """
    The API client for the Comment Resource.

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

        self.with_streaming_response = _CommentClientStreaming(self)
        self.with_raw_response = _CommentClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def search(
        self,
        *,
        resource_rid: core.RID,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        sort_order: typing.Optional[comments_models.SortOrder] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> comments_models.SearchCommentsResponse:
        """
        Search for comments on a specific Foundry resource identified by its RID. Supports any resource type
        (objects, datasets, etc.). Includes pagination and configurable sort order.


        Required scopes: [api:comments-read]

        :param resource_rid: The RID of the Foundry resource to retrieve comments for (objects, datasets, etc.).
        :type resource_rid: RID
        :param page_size: The number of comments to return per page. Defaults to 100, with a maximum of 1000.
        :type page_size: Optional[PageSize]
        :param page_token: Token for retrieving the next page of results from a previous request.
        :type page_token: Optional[PageToken]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param sort_order: The order to sort comments. Defaults to NEWEST_TO_OLDEST.
        :type sort_order: Optional[SortOrder]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: comments_models.SearchCommentsResponse

        :raises ResourcePermissionDenied: The user does not have permission to access the requested resource.
        :raises SearchCommentsPermissionDenied: Could not search the Comment.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/comments/search",
                query_params={
                    "preview": preview,
                },
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=comments_models.SearchCommentsRequest(
                    resource_rid=resource_rid,
                    sort_order=sort_order,
                    page_size=page_size,
                    page_token=page_token,
                ),
                response_type=comments_models.SearchCommentsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "ResourcePermissionDenied": comments_errors.ResourcePermissionDenied,
                    "SearchCommentsPermissionDenied": comments_errors.SearchCommentsPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _CommentClientRaw:
    def __init__(self, client: CommentClient) -> None:
        def search(_: comments_models.SearchCommentsResponse): ...

        self.search = core.with_raw_response(search, client.search)


class _CommentClientStreaming:
    def __init__(self, client: CommentClient) -> None:
        def search(_: comments_models.SearchCommentsResponse): ...

        self.search = core.with_streaming_response(search, client.search)


class AsyncCommentClient:
    """
    The API client for the Comment Resource.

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

        self.with_streaming_response = _AsyncCommentClientStreaming(self)
        self.with_raw_response = _AsyncCommentClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def search(
        self,
        *,
        resource_rid: core.RID,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        sort_order: typing.Optional[comments_models.SortOrder] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[comments_models.SearchCommentsResponse]:
        """
        Search for comments on a specific Foundry resource identified by its RID. Supports any resource type
        (objects, datasets, etc.). Includes pagination and configurable sort order.


        Required scopes: [api:comments-read]

        :param resource_rid: The RID of the Foundry resource to retrieve comments for (objects, datasets, etc.).
        :type resource_rid: RID
        :param page_size: The number of comments to return per page. Defaults to 100, with a maximum of 1000.
        :type page_size: Optional[PageSize]
        :param page_token: Token for retrieving the next page of results from a previous request.
        :type page_token: Optional[PageToken]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param sort_order: The order to sort comments. Defaults to NEWEST_TO_OLDEST.
        :type sort_order: Optional[SortOrder]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[comments_models.SearchCommentsResponse]

        :raises ResourcePermissionDenied: The user does not have permission to access the requested resource.
        :raises SearchCommentsPermissionDenied: Could not search the Comment.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/comments/search",
                query_params={
                    "preview": preview,
                },
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=comments_models.SearchCommentsRequest(
                    resource_rid=resource_rid,
                    sort_order=sort_order,
                    page_size=page_size,
                    page_token=page_token,
                ),
                response_type=comments_models.SearchCommentsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "ResourcePermissionDenied": comments_errors.ResourcePermissionDenied,
                    "SearchCommentsPermissionDenied": comments_errors.SearchCommentsPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _AsyncCommentClientRaw:
    def __init__(self, client: AsyncCommentClient) -> None:
        def search(_: comments_models.SearchCommentsResponse): ...

        self.search = core.async_with_raw_response(search, client.search)


class _AsyncCommentClientStreaming:
    def __init__(self, client: AsyncCommentClient) -> None:
        def search(_: comments_models.SearchCommentsResponse): ...

        self.search = core.async_with_streaming_response(search, client.search)
