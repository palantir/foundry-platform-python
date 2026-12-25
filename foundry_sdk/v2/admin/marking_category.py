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
from foundry_sdk.v2.admin import errors as admin_errors
from foundry_sdk.v2.admin import models as admin_models
from foundry_sdk.v2.core import errors as core_errors
from foundry_sdk.v2.core import models as core_models


class MarkingCategoryClient:
    """
    The API client for the MarkingCategory Resource.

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

        self.with_streaming_response = _MarkingCategoryClientStreaming(self)
        self.with_raw_response = _MarkingCategoryClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def create(
        self,
        *,
        description: admin_models.MarkingCategoryDescription,
        initial_permissions: admin_models.MarkingCategoryPermissions,
        name: admin_models.MarkingCategoryName,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> admin_models.MarkingCategory:
        """
        Creates a new MarkingCategory.

        Required scopes: [api:admin-write]

        :param description:
        :type description: MarkingCategoryDescription
        :param initial_permissions: The initial permissions for the Marking Category. This can be changed later through MarkingCategoryPermission operations. The provided permissions must include at least one ADMINISTER role assignment.  WARNING: If you do not list your own principal ID or the ID of a Group that you are a member of as an ADMINISTER, you will create a Marking Category that you cannot administer.
        :type initial_permissions: MarkingCategoryPermissions
        :param name:
        :type name: MarkingCategoryName
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: admin_models.MarkingCategory

        :raises CreateMarkingCategoryMissingInitialAdminRole: At least one ADMINISTER role assignment must be provided when creating a marking category.
        :raises CreateMarkingCategoryMissingOrganization: At least one organization must be provided when creating a marking category.
        :raises CreateMarkingCategoryPermissionDenied: Could not create the MarkingCategory.
        :raises PrincipalNotFound: A principal (User or Group) with the given PrincipalId could not be found
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/admin/markingCategories",
                query_params={
                    "preview": preview,
                },
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=admin_models.CreateMarkingCategoryRequest(
                    initial_permissions=initial_permissions,
                    name=name,
                    description=description,
                ),
                response_type=admin_models.MarkingCategory,
                request_timeout=request_timeout,
                throwable_errors={
                    "CreateMarkingCategoryMissingInitialAdminRole": admin_errors.CreateMarkingCategoryMissingInitialAdminRole,
                    "CreateMarkingCategoryMissingOrganization": admin_errors.CreateMarkingCategoryMissingOrganization,
                    "CreateMarkingCategoryPermissionDenied": admin_errors.CreateMarkingCategoryPermissionDenied,
                    "PrincipalNotFound": admin_errors.PrincipalNotFound,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def get(
        self,
        marking_category_id: admin_models.MarkingCategoryId,
        *,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> admin_models.MarkingCategory:
        """
        Get the MarkingCategory with the specified id.

        Required scopes: [api:admin-read]

        :param marking_category_id:
        :type marking_category_id: MarkingCategoryId
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: admin_models.MarkingCategory

        :raises GetMarkingCategoryPermissionDenied: The provided token does not have permission to view the marking category.
        :raises MarkingCategoryNotFound: The given MarkingCategory could not be found.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/admin/markingCategories/{markingCategoryId}",
                query_params={},
                path_params={
                    "markingCategoryId": marking_category_id,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=admin_models.MarkingCategory,
                request_timeout=request_timeout,
                throwable_errors={
                    "GetMarkingCategoryPermissionDenied": admin_errors.GetMarkingCategoryPermissionDenied,
                    "MarkingCategoryNotFound": admin_errors.MarkingCategoryNotFound,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def list(
        self,
        *,
        include_deleted: typing.Optional[bool] = None,
        marking_type: typing.Optional[admin_models.MarkingType] = None,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> core.ResourceIterator[admin_models.MarkingCategory]:
        """
        Default page size 100. Maximum page size 1000.

        Required scopes: [api:admin-read]

        :param include_deleted: Whether to include deleted Marking Categories. Defaults to true when omitted.
        :type include_deleted: Optional[bool]
        :param marking_type: The marking type of the Marking Categories to return. Defaults to all marking types when omitted.
        :type marking_type: Optional[MarkingType]
        :param page_size: The page size to use for the endpoint.
        :type page_size: Optional[PageSize]
        :param page_token: The page token indicates where to start paging. This should be omitted from the first page's request. To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response and use it to populate the `pageToken` field of the next request.
        :type page_token: Optional[PageToken]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: core.ResourceIterator[admin_models.MarkingCategory]

        :raises InvalidPageSize: The provided page size was zero or negative. Page sizes must be greater than zero.
        :raises UnknownMarkingType: The provided marking type is not recognized.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/admin/markingCategories",
                query_params={
                    "includeDeleted": include_deleted,
                    "markingType": marking_type,
                    "pageSize": page_size,
                    "pageToken": page_token,
                },
                path_params={},
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=admin_models.ListMarkingCategoriesResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "InvalidPageSize": core_errors.InvalidPageSize,
                    "UnknownMarkingType": admin_errors.UnknownMarkingType,
                },
                response_mode=_sdk_internal.get("response_mode", "ITERATOR"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def replace(
        self,
        marking_category_id: admin_models.MarkingCategoryId,
        *,
        description: admin_models.MarkingCategoryDescription,
        name: admin_models.MarkingCategoryName,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> admin_models.MarkingCategory:
        """
        Replace the MarkingCategory with the specified id.

        Required scopes: [api:admin-write]

        :param marking_category_id:
        :type marking_category_id: MarkingCategoryId
        :param description:
        :type description: MarkingCategoryDescription
        :param name:
        :type name: MarkingCategoryName
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: admin_models.MarkingCategory

        :raises GetMarkingCategoryPermissionDenied: The provided token does not have permission to view the marking category.
        :raises MarkingCategoryNotFound: The given MarkingCategory could not be found.
        :raises ReplaceMarkingCategoryPermissionDenied: Could not replace the MarkingCategory.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="PUT",
                resource_path="/v2/admin/markingCategories/{markingCategoryId}",
                query_params={
                    "preview": preview,
                },
                path_params={
                    "markingCategoryId": marking_category_id,
                },
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=admin_models.ReplaceMarkingCategoryRequest(
                    name=name,
                    description=description,
                ),
                response_type=admin_models.MarkingCategory,
                request_timeout=request_timeout,
                throwable_errors={
                    "GetMarkingCategoryPermissionDenied": admin_errors.GetMarkingCategoryPermissionDenied,
                    "MarkingCategoryNotFound": admin_errors.MarkingCategoryNotFound,
                    "ReplaceMarkingCategoryPermissionDenied": admin_errors.ReplaceMarkingCategoryPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _MarkingCategoryClientRaw:
    def __init__(self, client: MarkingCategoryClient) -> None:
        def create(_: admin_models.MarkingCategory): ...
        def get(_: admin_models.MarkingCategory): ...
        def list(_: admin_models.ListMarkingCategoriesResponse): ...
        def replace(_: admin_models.MarkingCategory): ...

        self.create = core.with_raw_response(create, client.create)
        self.get = core.with_raw_response(get, client.get)
        self.list = core.with_raw_response(list, client.list)
        self.replace = core.with_raw_response(replace, client.replace)


class _MarkingCategoryClientStreaming:
    def __init__(self, client: MarkingCategoryClient) -> None:
        def create(_: admin_models.MarkingCategory): ...
        def get(_: admin_models.MarkingCategory): ...
        def list(_: admin_models.ListMarkingCategoriesResponse): ...
        def replace(_: admin_models.MarkingCategory): ...

        self.create = core.with_streaming_response(create, client.create)
        self.get = core.with_streaming_response(get, client.get)
        self.list = core.with_streaming_response(list, client.list)
        self.replace = core.with_streaming_response(replace, client.replace)


class AsyncMarkingCategoryClient:
    """
    The API client for the MarkingCategory Resource.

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

        self.with_streaming_response = _AsyncMarkingCategoryClientStreaming(self)
        self.with_raw_response = _AsyncMarkingCategoryClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def create(
        self,
        *,
        description: admin_models.MarkingCategoryDescription,
        initial_permissions: admin_models.MarkingCategoryPermissions,
        name: admin_models.MarkingCategoryName,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[admin_models.MarkingCategory]:
        """
        Creates a new MarkingCategory.

        Required scopes: [api:admin-write]

        :param description:
        :type description: MarkingCategoryDescription
        :param initial_permissions: The initial permissions for the Marking Category. This can be changed later through MarkingCategoryPermission operations. The provided permissions must include at least one ADMINISTER role assignment.  WARNING: If you do not list your own principal ID or the ID of a Group that you are a member of as an ADMINISTER, you will create a Marking Category that you cannot administer.
        :type initial_permissions: MarkingCategoryPermissions
        :param name:
        :type name: MarkingCategoryName
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[admin_models.MarkingCategory]

        :raises CreateMarkingCategoryMissingInitialAdminRole: At least one ADMINISTER role assignment must be provided when creating a marking category.
        :raises CreateMarkingCategoryMissingOrganization: At least one organization must be provided when creating a marking category.
        :raises CreateMarkingCategoryPermissionDenied: Could not create the MarkingCategory.
        :raises PrincipalNotFound: A principal (User or Group) with the given PrincipalId could not be found
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/admin/markingCategories",
                query_params={
                    "preview": preview,
                },
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=admin_models.CreateMarkingCategoryRequest(
                    initial_permissions=initial_permissions,
                    name=name,
                    description=description,
                ),
                response_type=admin_models.MarkingCategory,
                request_timeout=request_timeout,
                throwable_errors={
                    "CreateMarkingCategoryMissingInitialAdminRole": admin_errors.CreateMarkingCategoryMissingInitialAdminRole,
                    "CreateMarkingCategoryMissingOrganization": admin_errors.CreateMarkingCategoryMissingOrganization,
                    "CreateMarkingCategoryPermissionDenied": admin_errors.CreateMarkingCategoryPermissionDenied,
                    "PrincipalNotFound": admin_errors.PrincipalNotFound,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def get(
        self,
        marking_category_id: admin_models.MarkingCategoryId,
        *,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[admin_models.MarkingCategory]:
        """
        Get the MarkingCategory with the specified id.

        Required scopes: [api:admin-read]

        :param marking_category_id:
        :type marking_category_id: MarkingCategoryId
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[admin_models.MarkingCategory]

        :raises GetMarkingCategoryPermissionDenied: The provided token does not have permission to view the marking category.
        :raises MarkingCategoryNotFound: The given MarkingCategory could not be found.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/admin/markingCategories/{markingCategoryId}",
                query_params={},
                path_params={
                    "markingCategoryId": marking_category_id,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=admin_models.MarkingCategory,
                request_timeout=request_timeout,
                throwable_errors={
                    "GetMarkingCategoryPermissionDenied": admin_errors.GetMarkingCategoryPermissionDenied,
                    "MarkingCategoryNotFound": admin_errors.MarkingCategoryNotFound,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def list(
        self,
        *,
        include_deleted: typing.Optional[bool] = None,
        marking_type: typing.Optional[admin_models.MarkingType] = None,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> core.AsyncResourceIterator[admin_models.MarkingCategory]:
        """
        Default page size 100. Maximum page size 1000.

        Required scopes: [api:admin-read]

        :param include_deleted: Whether to include deleted Marking Categories. Defaults to true when omitted.
        :type include_deleted: Optional[bool]
        :param marking_type: The marking type of the Marking Categories to return. Defaults to all marking types when omitted.
        :type marking_type: Optional[MarkingType]
        :param page_size: The page size to use for the endpoint.
        :type page_size: Optional[PageSize]
        :param page_token: The page token indicates where to start paging. This should be omitted from the first page's request. To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response and use it to populate the `pageToken` field of the next request.
        :type page_token: Optional[PageToken]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: core.AsyncResourceIterator[admin_models.MarkingCategory]

        :raises InvalidPageSize: The provided page size was zero or negative. Page sizes must be greater than zero.
        :raises UnknownMarkingType: The provided marking type is not recognized.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/admin/markingCategories",
                query_params={
                    "includeDeleted": include_deleted,
                    "markingType": marking_type,
                    "pageSize": page_size,
                    "pageToken": page_token,
                },
                path_params={},
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=admin_models.ListMarkingCategoriesResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "InvalidPageSize": core_errors.InvalidPageSize,
                    "UnknownMarkingType": admin_errors.UnknownMarkingType,
                },
                response_mode=_sdk_internal.get("response_mode", "ITERATOR"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def replace(
        self,
        marking_category_id: admin_models.MarkingCategoryId,
        *,
        description: admin_models.MarkingCategoryDescription,
        name: admin_models.MarkingCategoryName,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[admin_models.MarkingCategory]:
        """
        Replace the MarkingCategory with the specified id.

        Required scopes: [api:admin-write]

        :param marking_category_id:
        :type marking_category_id: MarkingCategoryId
        :param description:
        :type description: MarkingCategoryDescription
        :param name:
        :type name: MarkingCategoryName
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[admin_models.MarkingCategory]

        :raises GetMarkingCategoryPermissionDenied: The provided token does not have permission to view the marking category.
        :raises MarkingCategoryNotFound: The given MarkingCategory could not be found.
        :raises ReplaceMarkingCategoryPermissionDenied: Could not replace the MarkingCategory.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="PUT",
                resource_path="/v2/admin/markingCategories/{markingCategoryId}",
                query_params={
                    "preview": preview,
                },
                path_params={
                    "markingCategoryId": marking_category_id,
                },
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=admin_models.ReplaceMarkingCategoryRequest(
                    name=name,
                    description=description,
                ),
                response_type=admin_models.MarkingCategory,
                request_timeout=request_timeout,
                throwable_errors={
                    "GetMarkingCategoryPermissionDenied": admin_errors.GetMarkingCategoryPermissionDenied,
                    "MarkingCategoryNotFound": admin_errors.MarkingCategoryNotFound,
                    "ReplaceMarkingCategoryPermissionDenied": admin_errors.ReplaceMarkingCategoryPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _AsyncMarkingCategoryClientRaw:
    def __init__(self, client: AsyncMarkingCategoryClient) -> None:
        def create(_: admin_models.MarkingCategory): ...
        def get(_: admin_models.MarkingCategory): ...
        def list(_: admin_models.ListMarkingCategoriesResponse): ...
        def replace(_: admin_models.MarkingCategory): ...

        self.create = core.async_with_raw_response(create, client.create)
        self.get = core.async_with_raw_response(get, client.get)
        self.list = core.async_with_raw_response(list, client.list)
        self.replace = core.async_with_raw_response(replace, client.replace)


class _AsyncMarkingCategoryClientStreaming:
    def __init__(self, client: AsyncMarkingCategoryClient) -> None:
        def create(_: admin_models.MarkingCategory): ...
        def get(_: admin_models.MarkingCategory): ...
        def list(_: admin_models.ListMarkingCategoriesResponse): ...
        def replace(_: admin_models.MarkingCategory): ...

        self.create = core.async_with_streaming_response(create, client.create)
        self.get = core.async_with_streaming_response(get, client.get)
        self.list = core.async_with_streaming_response(list, client.list)
        self.replace = core.async_with_streaming_response(replace, client.replace)
