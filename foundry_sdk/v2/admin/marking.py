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
from functools import cached_property

import annotated_types
import pydantic
import typing_extensions

from foundry_sdk import _core as core
from foundry_sdk import _errors as errors
from foundry_sdk.v2.admin import errors as admin_errors
from foundry_sdk.v2.admin import models as admin_models
from foundry_sdk.v2.core import errors as core_errors
from foundry_sdk.v2.core import models as core_models


class MarkingClient:
    """
    The API client for the Marking Resource.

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

        self.with_streaming_response = _MarkingClientStreaming(self)
        self.with_raw_response = _MarkingClientRaw(self)

    @cached_property
    def MarkingMember(self):
        from foundry_sdk.v2.admin.marking_member import MarkingMemberClient

        return MarkingMemberClient(
            auth=self._auth,
            hostname=self._hostname_supplier,
            config=self._config,
        )

    @cached_property
    def MarkingRoleAssignment(self):
        from foundry_sdk.v2.admin.marking_role_assignment import MarkingRoleAssignmentClient  # NOQA

        return MarkingRoleAssignmentClient(
            auth=self._auth,
            hostname=self._hostname_supplier,
            config=self._config,
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def canonicalize(
        self,
        *,
        marking_ids: typing.List[core_models.MarkingId],
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> admin_models.CanonicalizeMarkingsResponse:
        """
        Returns a canonical set of CBAC marking IDs for the supplied markings. Requires permission to view
        classification markings.


        Required scopes: [api:admin-read]

        :param marking_ids: The marking IDs to canonicalize.
        :type marking_ids: List[MarkingId]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: admin_models.CanonicalizeMarkingsResponse

        :raises CanonicalizeMarkingsPermissionDenied: You do not have permission to view classification markings.
        :raises CbacUnavailable: CBAC is not available.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/admin/markings/canonicalize",
                query_params={
                    "preview": preview,
                },
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=admin_models.CanonicalizeMarkingsRequest(
                    marking_ids=marking_ids,
                ),
                response_type=admin_models.CanonicalizeMarkingsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "CanonicalizeMarkingsPermissionDenied": admin_errors.CanonicalizeMarkingsPermissionDenied,
                    "CbacUnavailable": admin_errors.CbacUnavailable,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def create(
        self,
        *,
        category_id: admin_models.MarkingCategoryId,
        initial_members: typing.List[core_models.PrincipalId],
        initial_role_assignments: typing.List[admin_models.MarkingRoleUpdate],
        name: admin_models.MarkingName,
        description: typing.Optional[str] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> admin_models.Marking:
        """
        Creates a new Marking.

        Required scopes: [api:admin-write]

        :param category_id:
        :type category_id: MarkingCategoryId
        :param initial_members: Users and Groups that will be able to view resources protected by this Marking. This can be changed later through the MarkingMember operations.
        :type initial_members: List[PrincipalId]
        :param initial_role_assignments: The initial roles that will be assigned when the Marking is created. At least one ADMINISTER role must be provided. This can be changed later through the MarkingRoleAssignment operations.  WARNING: If you do not include your own principal ID or the ID of a Group that you are a member of, you will create a Marking that you cannot administer.
        :type initial_role_assignments: List[MarkingRoleUpdate]
        :param name:
        :type name: MarkingName
        :param description:
        :type description: Optional[str]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: admin_models.Marking

        :raises CreateMarkingMissingInitialAdminRole: At least one ADMINISTER role assignment must be provided when creating a marking.
        :raises CreateMarkingPermissionDenied: Could not create the Marking.
        :raises GetMarkingCategoryPermissionDenied: The provided token does not have permission to view the marking category.
        :raises MarkingCategoryNotFound: The given MarkingCategory could not be found.
        :raises MarkingNameInCategoryAlreadyExists: A marking with the same name already exists in the category.
        :raises MarkingNameIsEmpty: The marking name is empty.
        :raises PrincipalNotFound: A principal (User or Group) with the given PrincipalId could not be found
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/admin/markings",
                query_params={},
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=admin_models.CreateMarkingRequest(
                    initial_role_assignments=initial_role_assignments,
                    initial_members=initial_members,
                    name=name,
                    description=description,
                    category_id=category_id,
                ),
                response_type=admin_models.Marking,
                request_timeout=request_timeout,
                throwable_errors={
                    "CreateMarkingMissingInitialAdminRole": admin_errors.CreateMarkingMissingInitialAdminRole,
                    "CreateMarkingPermissionDenied": admin_errors.CreateMarkingPermissionDenied,
                    "GetMarkingCategoryPermissionDenied": admin_errors.GetMarkingCategoryPermissionDenied,
                    "MarkingCategoryNotFound": admin_errors.MarkingCategoryNotFound,
                    "MarkingNameInCategoryAlreadyExists": admin_errors.MarkingNameInCategoryAlreadyExists,
                    "MarkingNameIsEmpty": admin_errors.MarkingNameIsEmpty,
                    "PrincipalNotFound": admin_errors.PrincipalNotFound,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def flatten(
        self,
        *,
        marking_expressions: typing.List[admin_models.MarkingExpression],
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> admin_models.FlattenMarkingExpressionsResponse:
        """
        Flattens up to 1,000 marking expressions. For each expression, returns a set of markings with the same
        access requirement, or a stricter one if an exact flat representation is unavailable. You must have
        permission to view every input marking. Each clause must contain markings from one category; a clause
        in a conjunctive category must contain exactly one marking.


        Required scopes: [api:admin-read]

        :param marking_expressions: The expressions to flatten, in result order.
        :type marking_expressions: List[MarkingExpression]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: admin_models.FlattenMarkingExpressionsResponse

        :raises FlattenMarkingExpressionsBatchLimitExceeded: Cannot flatten more than 1,000 marking expressions in one request.
        :raises FlattenMarkingExpressionsPermissionDenied: You do not have permission to view one or more of the supplied markings.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/admin/markings/flatten",
                query_params={
                    "preview": preview,
                },
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=admin_models.FlattenMarkingExpressionsRequest(
                    marking_expressions=marking_expressions,
                ),
                response_type=admin_models.FlattenMarkingExpressionsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "FlattenMarkingExpressionsBatchLimitExceeded": admin_errors.FlattenMarkingExpressionsBatchLimitExceeded,
                    "FlattenMarkingExpressionsPermissionDenied": admin_errors.FlattenMarkingExpressionsPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def get(
        self,
        marking_id: core_models.MarkingId,
        *,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> admin_models.Marking:
        """
        Get the Marking with the specified id.

        Required scopes: [api:admin-read]

        :param marking_id:
        :type marking_id: MarkingId
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: admin_models.Marking

        :raises GetMarkingPermissionDenied: The provided token does not have permission to view the marking.
        :raises MarkingNotFound: The given Marking could not be found.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/admin/markings/{markingId}",
                query_params={},
                path_params={
                    "markingId": marking_id,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=admin_models.Marking,
                request_timeout=request_timeout,
                throwable_errors={
                    "GetMarkingPermissionDenied": admin_errors.GetMarkingPermissionDenied,
                    "MarkingNotFound": admin_errors.MarkingNotFound,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def get_batch(
        self,
        body: typing_extensions.Annotated[
            typing.List[admin_models.GetMarkingsBatchRequestElement],
            annotated_types.Len(min_length=1, max_length=500),
        ],
        *,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> admin_models.GetMarkingsBatchResponse:
        """
        Execute multiple get requests on Marking.

        The maximum batch size for this endpoint is 500.

        Required scopes: [api:admin-read]

        :param body: Body of the request
        :type body: List[GetMarkingsBatchRequestElement]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: admin_models.GetMarkingsBatchResponse
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/admin/markings/getBatch",
                query_params={},
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=body,
                response_type=admin_models.GetMarkingsBatchResponse,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def list(
        self,
        *,
        category_ids: typing.Optional[typing.List[admin_models.MarkingCategoryId]] = None,
        include_deleted: typing.Optional[bool] = None,
        marking_type: typing.Optional[admin_models.MarkingType] = None,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        roles: typing.Optional[typing.List[admin_models.MarkingRoleFilter]] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> core.ResourceIterator[admin_models.Marking]:
        """
        Default page size 100. Maximum page size 1000.

        Required scopes: [api:admin-read]

        :param category_ids: Only return Markings in one of these Marking Categories. Returns Markings in all Marking Categories when empty. Marking Category IDs that do not exist or that the token cannot view match no Markings.
        :type category_ids: Optional[List[MarkingCategoryId]]
        :param include_deleted: Whether to include deleted Markings. Defaults to true when omitted.
        :type include_deleted: Optional[bool]
        :param marking_type: The marking type of the Markings to return. Defaults to all marking types when omitted.
        :type marking_type: Optional[MarkingType]
        :param page_size: The page size to use for the endpoint.
        :type page_size: Optional[PageSize]
        :param page_token: The page token indicates where to start paging. This should be omitted from the first page's request. To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response and use it to populate the `pageToken` field of the next request.
        :type page_token: Optional[PageToken]
        :param roles: Only return Markings on which the token holds all of these roles. Returns Markings regardless of role when empty.
        :type roles: Optional[List[MarkingRoleFilter]]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: core.ResourceIterator[admin_models.Marking]

        :raises InvalidPageSize: The provided page size was zero or negative. Page sizes must be greater than zero.
        :raises UnknownMarkingRoleFilter: The provided marking role filter is not recognized.
        :raises UnknownMarkingType: The provided marking type is not recognized.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/admin/markings",
                query_params={
                    "categoryIds": category_ids,
                    "includeDeleted": include_deleted,
                    "markingType": marking_type,
                    "pageSize": page_size,
                    "pageToken": page_token,
                    "roles": roles,
                },
                path_params={},
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=admin_models.ListMarkingsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "InvalidPageSize": core_errors.InvalidPageSize,
                    "UnknownMarkingRoleFilter": admin_errors.UnknownMarkingRoleFilter,
                    "UnknownMarkingType": admin_errors.UnknownMarkingType,
                },
                response_mode=_sdk_internal.get("response_mode", "ITERATOR"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def parse_classifications(
        self,
        *,
        classification_strings: typing.List[str],
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> admin_models.ParseClassificationsResponse:
        """
        Parses classification marking strings (e.g. `MTS//MNF`) into their component marking IDs.
        Strings that cannot be parsed are returned in `errors` with a human-readable message.


        Required scopes: [api:admin-read]

        :param classification_strings: The classification strings to parse, e.g. `MTS//MNF`. Requests must contain between 1 and 1000 entries. Duplicate entries count toward this limit but are parsed only once. An empty list returns a `MissingBatchRequest` error, and more than 1000 entries returns a `BatchRequestSizeExceededLimit` error.
        :type classification_strings: List[str]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: admin_models.ParseClassificationsResponse

        :raises BatchRequestSizeExceededLimit: The submitted batch request was too large.
        :raises CbacUnavailable: CBAC is not available.
        :raises MissingBatchRequest: Batch requests must contain at least one element.
        :raises ParseClassificationsPermissionDenied: The provided token does not have permission to parse the given classification strings.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/admin/markings/parseClassifications",
                query_params={},
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=admin_models.ParseClassificationsRequest(
                    classification_strings=classification_strings,
                ),
                response_type=admin_models.ParseClassificationsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "BatchRequestSizeExceededLimit": core_errors.BatchRequestSizeExceededLimit,
                    "CbacUnavailable": admin_errors.CbacUnavailable,
                    "MissingBatchRequest": core_errors.MissingBatchRequest,
                    "ParseClassificationsPermissionDenied": admin_errors.ParseClassificationsPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def replace(
        self,
        marking_id: core_models.MarkingId,
        *,
        name: admin_models.MarkingName,
        description: typing.Optional[str] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> admin_models.Marking:
        """
        Replace the Marking with the specified id.

        Required scopes: [api:admin-write]

        :param marking_id:
        :type marking_id: MarkingId
        :param name:
        :type name: MarkingName
        :param description:
        :type description: Optional[str]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: admin_models.Marking

        :raises GetMarkingCategoryPermissionDenied: The provided token does not have permission to view the marking category.
        :raises GetMarkingPermissionDenied: The provided token does not have permission to view the marking.
        :raises MarkingNameInCategoryAlreadyExists: A marking with the same name already exists in the category.
        :raises MarkingNameIsEmpty: The marking name is empty.
        :raises MarkingNotFound: The given Marking could not be found.
        :raises ReplaceMarkingPermissionDenied: Could not replace the Marking.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="PUT",
                resource_path="/v2/admin/markings/{markingId}",
                query_params={},
                path_params={
                    "markingId": marking_id,
                },
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=admin_models.ReplaceMarkingRequest(
                    name=name,
                    description=description,
                ),
                response_type=admin_models.Marking,
                request_timeout=request_timeout,
                throwable_errors={
                    "GetMarkingCategoryPermissionDenied": admin_errors.GetMarkingCategoryPermissionDenied,
                    "GetMarkingPermissionDenied": admin_errors.GetMarkingPermissionDenied,
                    "MarkingNameInCategoryAlreadyExists": admin_errors.MarkingNameInCategoryAlreadyExists,
                    "MarkingNameIsEmpty": admin_errors.MarkingNameIsEmpty,
                    "MarkingNotFound": admin_errors.MarkingNotFound,
                    "ReplaceMarkingPermissionDenied": admin_errors.ReplaceMarkingPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _MarkingClientRaw:
    def __init__(self, client: MarkingClient) -> None:
        def canonicalize(_: admin_models.CanonicalizeMarkingsResponse): ...
        def create(_: admin_models.Marking): ...
        def flatten(_: admin_models.FlattenMarkingExpressionsResponse): ...
        def get(_: admin_models.Marking): ...
        def get_batch(_: admin_models.GetMarkingsBatchResponse): ...
        def list(_: admin_models.ListMarkingsResponse): ...
        def parse_classifications(_: admin_models.ParseClassificationsResponse): ...
        def replace(_: admin_models.Marking): ...

        self.canonicalize = core.with_raw_response(canonicalize, client.canonicalize)
        self.create = core.with_raw_response(create, client.create)
        self.flatten = core.with_raw_response(flatten, client.flatten)
        self.get = core.with_raw_response(get, client.get)
        self.get_batch = core.with_raw_response(get_batch, client.get_batch)
        self.list = core.with_raw_response(list, client.list)
        self.parse_classifications = core.with_raw_response(
            parse_classifications, client.parse_classifications
        )
        self.replace = core.with_raw_response(replace, client.replace)


class _MarkingClientStreaming:
    def __init__(self, client: MarkingClient) -> None:
        def canonicalize(_: admin_models.CanonicalizeMarkingsResponse): ...
        def create(_: admin_models.Marking): ...
        def flatten(_: admin_models.FlattenMarkingExpressionsResponse): ...
        def get(_: admin_models.Marking): ...
        def get_batch(_: admin_models.GetMarkingsBatchResponse): ...
        def list(_: admin_models.ListMarkingsResponse): ...
        def parse_classifications(_: admin_models.ParseClassificationsResponse): ...
        def replace(_: admin_models.Marking): ...

        self.canonicalize = core.with_streaming_response(canonicalize, client.canonicalize)
        self.create = core.with_streaming_response(create, client.create)
        self.flatten = core.with_streaming_response(flatten, client.flatten)
        self.get = core.with_streaming_response(get, client.get)
        self.get_batch = core.with_streaming_response(get_batch, client.get_batch)
        self.list = core.with_streaming_response(list, client.list)
        self.parse_classifications = core.with_streaming_response(
            parse_classifications, client.parse_classifications
        )
        self.replace = core.with_streaming_response(replace, client.replace)


class AsyncMarkingClient:
    """
    The API client for the Marking Resource.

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

        self.with_streaming_response = _AsyncMarkingClientStreaming(self)
        self.with_raw_response = _AsyncMarkingClientRaw(self)

    @cached_property
    def MarkingMember(self):
        from foundry_sdk.v2.admin.marking_member import AsyncMarkingMemberClient

        return AsyncMarkingMemberClient(
            auth=self._auth,
            hostname=self._hostname_supplier,
            config=self._config,
        )

    @cached_property
    def MarkingRoleAssignment(self):
        from foundry_sdk.v2.admin.marking_role_assignment import (
            AsyncMarkingRoleAssignmentClient,
        )  # NOQA

        return AsyncMarkingRoleAssignmentClient(
            auth=self._auth,
            hostname=self._hostname_supplier,
            config=self._config,
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def canonicalize(
        self,
        *,
        marking_ids: typing.List[core_models.MarkingId],
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[admin_models.CanonicalizeMarkingsResponse]:
        """
        Returns a canonical set of CBAC marking IDs for the supplied markings. Requires permission to view
        classification markings.


        Required scopes: [api:admin-read]

        :param marking_ids: The marking IDs to canonicalize.
        :type marking_ids: List[MarkingId]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[admin_models.CanonicalizeMarkingsResponse]

        :raises CanonicalizeMarkingsPermissionDenied: You do not have permission to view classification markings.
        :raises CbacUnavailable: CBAC is not available.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/admin/markings/canonicalize",
                query_params={
                    "preview": preview,
                },
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=admin_models.CanonicalizeMarkingsRequest(
                    marking_ids=marking_ids,
                ),
                response_type=admin_models.CanonicalizeMarkingsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "CanonicalizeMarkingsPermissionDenied": admin_errors.CanonicalizeMarkingsPermissionDenied,
                    "CbacUnavailable": admin_errors.CbacUnavailable,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def create(
        self,
        *,
        category_id: admin_models.MarkingCategoryId,
        initial_members: typing.List[core_models.PrincipalId],
        initial_role_assignments: typing.List[admin_models.MarkingRoleUpdate],
        name: admin_models.MarkingName,
        description: typing.Optional[str] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[admin_models.Marking]:
        """
        Creates a new Marking.

        Required scopes: [api:admin-write]

        :param category_id:
        :type category_id: MarkingCategoryId
        :param initial_members: Users and Groups that will be able to view resources protected by this Marking. This can be changed later through the MarkingMember operations.
        :type initial_members: List[PrincipalId]
        :param initial_role_assignments: The initial roles that will be assigned when the Marking is created. At least one ADMINISTER role must be provided. This can be changed later through the MarkingRoleAssignment operations.  WARNING: If you do not include your own principal ID or the ID of a Group that you are a member of, you will create a Marking that you cannot administer.
        :type initial_role_assignments: List[MarkingRoleUpdate]
        :param name:
        :type name: MarkingName
        :param description:
        :type description: Optional[str]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[admin_models.Marking]

        :raises CreateMarkingMissingInitialAdminRole: At least one ADMINISTER role assignment must be provided when creating a marking.
        :raises CreateMarkingPermissionDenied: Could not create the Marking.
        :raises GetMarkingCategoryPermissionDenied: The provided token does not have permission to view the marking category.
        :raises MarkingCategoryNotFound: The given MarkingCategory could not be found.
        :raises MarkingNameInCategoryAlreadyExists: A marking with the same name already exists in the category.
        :raises MarkingNameIsEmpty: The marking name is empty.
        :raises PrincipalNotFound: A principal (User or Group) with the given PrincipalId could not be found
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/admin/markings",
                query_params={},
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=admin_models.CreateMarkingRequest(
                    initial_role_assignments=initial_role_assignments,
                    initial_members=initial_members,
                    name=name,
                    description=description,
                    category_id=category_id,
                ),
                response_type=admin_models.Marking,
                request_timeout=request_timeout,
                throwable_errors={
                    "CreateMarkingMissingInitialAdminRole": admin_errors.CreateMarkingMissingInitialAdminRole,
                    "CreateMarkingPermissionDenied": admin_errors.CreateMarkingPermissionDenied,
                    "GetMarkingCategoryPermissionDenied": admin_errors.GetMarkingCategoryPermissionDenied,
                    "MarkingCategoryNotFound": admin_errors.MarkingCategoryNotFound,
                    "MarkingNameInCategoryAlreadyExists": admin_errors.MarkingNameInCategoryAlreadyExists,
                    "MarkingNameIsEmpty": admin_errors.MarkingNameIsEmpty,
                    "PrincipalNotFound": admin_errors.PrincipalNotFound,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def flatten(
        self,
        *,
        marking_expressions: typing.List[admin_models.MarkingExpression],
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[admin_models.FlattenMarkingExpressionsResponse]:
        """
        Flattens up to 1,000 marking expressions. For each expression, returns a set of markings with the same
        access requirement, or a stricter one if an exact flat representation is unavailable. You must have
        permission to view every input marking. Each clause must contain markings from one category; a clause
        in a conjunctive category must contain exactly one marking.


        Required scopes: [api:admin-read]

        :param marking_expressions: The expressions to flatten, in result order.
        :type marking_expressions: List[MarkingExpression]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[admin_models.FlattenMarkingExpressionsResponse]

        :raises FlattenMarkingExpressionsBatchLimitExceeded: Cannot flatten more than 1,000 marking expressions in one request.
        :raises FlattenMarkingExpressionsPermissionDenied: You do not have permission to view one or more of the supplied markings.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/admin/markings/flatten",
                query_params={
                    "preview": preview,
                },
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=admin_models.FlattenMarkingExpressionsRequest(
                    marking_expressions=marking_expressions,
                ),
                response_type=admin_models.FlattenMarkingExpressionsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "FlattenMarkingExpressionsBatchLimitExceeded": admin_errors.FlattenMarkingExpressionsBatchLimitExceeded,
                    "FlattenMarkingExpressionsPermissionDenied": admin_errors.FlattenMarkingExpressionsPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def get(
        self,
        marking_id: core_models.MarkingId,
        *,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[admin_models.Marking]:
        """
        Get the Marking with the specified id.

        Required scopes: [api:admin-read]

        :param marking_id:
        :type marking_id: MarkingId
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[admin_models.Marking]

        :raises GetMarkingPermissionDenied: The provided token does not have permission to view the marking.
        :raises MarkingNotFound: The given Marking could not be found.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/admin/markings/{markingId}",
                query_params={},
                path_params={
                    "markingId": marking_id,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=admin_models.Marking,
                request_timeout=request_timeout,
                throwable_errors={
                    "GetMarkingPermissionDenied": admin_errors.GetMarkingPermissionDenied,
                    "MarkingNotFound": admin_errors.MarkingNotFound,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def get_batch(
        self,
        body: typing_extensions.Annotated[
            typing.List[admin_models.GetMarkingsBatchRequestElement],
            annotated_types.Len(min_length=1, max_length=500),
        ],
        *,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[admin_models.GetMarkingsBatchResponse]:
        """
        Execute multiple get requests on Marking.

        The maximum batch size for this endpoint is 500.

        Required scopes: [api:admin-read]

        :param body: Body of the request
        :type body: List[GetMarkingsBatchRequestElement]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[admin_models.GetMarkingsBatchResponse]
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/admin/markings/getBatch",
                query_params={},
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=body,
                response_type=admin_models.GetMarkingsBatchResponse,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def list(
        self,
        *,
        category_ids: typing.Optional[typing.List[admin_models.MarkingCategoryId]] = None,
        include_deleted: typing.Optional[bool] = None,
        marking_type: typing.Optional[admin_models.MarkingType] = None,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        roles: typing.Optional[typing.List[admin_models.MarkingRoleFilter]] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> core.AsyncResourceIterator[admin_models.Marking]:
        """
        Default page size 100. Maximum page size 1000.

        Required scopes: [api:admin-read]

        :param category_ids: Only return Markings in one of these Marking Categories. Returns Markings in all Marking Categories when empty. Marking Category IDs that do not exist or that the token cannot view match no Markings.
        :type category_ids: Optional[List[MarkingCategoryId]]
        :param include_deleted: Whether to include deleted Markings. Defaults to true when omitted.
        :type include_deleted: Optional[bool]
        :param marking_type: The marking type of the Markings to return. Defaults to all marking types when omitted.
        :type marking_type: Optional[MarkingType]
        :param page_size: The page size to use for the endpoint.
        :type page_size: Optional[PageSize]
        :param page_token: The page token indicates where to start paging. This should be omitted from the first page's request. To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response and use it to populate the `pageToken` field of the next request.
        :type page_token: Optional[PageToken]
        :param roles: Only return Markings on which the token holds all of these roles. Returns Markings regardless of role when empty.
        :type roles: Optional[List[MarkingRoleFilter]]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: core.AsyncResourceIterator[admin_models.Marking]

        :raises InvalidPageSize: The provided page size was zero or negative. Page sizes must be greater than zero.
        :raises UnknownMarkingRoleFilter: The provided marking role filter is not recognized.
        :raises UnknownMarkingType: The provided marking type is not recognized.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/admin/markings",
                query_params={
                    "categoryIds": category_ids,
                    "includeDeleted": include_deleted,
                    "markingType": marking_type,
                    "pageSize": page_size,
                    "pageToken": page_token,
                    "roles": roles,
                },
                path_params={},
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=admin_models.ListMarkingsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "InvalidPageSize": core_errors.InvalidPageSize,
                    "UnknownMarkingRoleFilter": admin_errors.UnknownMarkingRoleFilter,
                    "UnknownMarkingType": admin_errors.UnknownMarkingType,
                },
                response_mode=_sdk_internal.get("response_mode", "ITERATOR"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def parse_classifications(
        self,
        *,
        classification_strings: typing.List[str],
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[admin_models.ParseClassificationsResponse]:
        """
        Parses classification marking strings (e.g. `MTS//MNF`) into their component marking IDs.
        Strings that cannot be parsed are returned in `errors` with a human-readable message.


        Required scopes: [api:admin-read]

        :param classification_strings: The classification strings to parse, e.g. `MTS//MNF`. Requests must contain between 1 and 1000 entries. Duplicate entries count toward this limit but are parsed only once. An empty list returns a `MissingBatchRequest` error, and more than 1000 entries returns a `BatchRequestSizeExceededLimit` error.
        :type classification_strings: List[str]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[admin_models.ParseClassificationsResponse]

        :raises BatchRequestSizeExceededLimit: The submitted batch request was too large.
        :raises CbacUnavailable: CBAC is not available.
        :raises MissingBatchRequest: Batch requests must contain at least one element.
        :raises ParseClassificationsPermissionDenied: The provided token does not have permission to parse the given classification strings.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/admin/markings/parseClassifications",
                query_params={},
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=admin_models.ParseClassificationsRequest(
                    classification_strings=classification_strings,
                ),
                response_type=admin_models.ParseClassificationsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "BatchRequestSizeExceededLimit": core_errors.BatchRequestSizeExceededLimit,
                    "CbacUnavailable": admin_errors.CbacUnavailable,
                    "MissingBatchRequest": core_errors.MissingBatchRequest,
                    "ParseClassificationsPermissionDenied": admin_errors.ParseClassificationsPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def replace(
        self,
        marking_id: core_models.MarkingId,
        *,
        name: admin_models.MarkingName,
        description: typing.Optional[str] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[admin_models.Marking]:
        """
        Replace the Marking with the specified id.

        Required scopes: [api:admin-write]

        :param marking_id:
        :type marking_id: MarkingId
        :param name:
        :type name: MarkingName
        :param description:
        :type description: Optional[str]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[admin_models.Marking]

        :raises GetMarkingCategoryPermissionDenied: The provided token does not have permission to view the marking category.
        :raises GetMarkingPermissionDenied: The provided token does not have permission to view the marking.
        :raises MarkingNameInCategoryAlreadyExists: A marking with the same name already exists in the category.
        :raises MarkingNameIsEmpty: The marking name is empty.
        :raises MarkingNotFound: The given Marking could not be found.
        :raises ReplaceMarkingPermissionDenied: Could not replace the Marking.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="PUT",
                resource_path="/v2/admin/markings/{markingId}",
                query_params={},
                path_params={
                    "markingId": marking_id,
                },
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=admin_models.ReplaceMarkingRequest(
                    name=name,
                    description=description,
                ),
                response_type=admin_models.Marking,
                request_timeout=request_timeout,
                throwable_errors={
                    "GetMarkingCategoryPermissionDenied": admin_errors.GetMarkingCategoryPermissionDenied,
                    "GetMarkingPermissionDenied": admin_errors.GetMarkingPermissionDenied,
                    "MarkingNameInCategoryAlreadyExists": admin_errors.MarkingNameInCategoryAlreadyExists,
                    "MarkingNameIsEmpty": admin_errors.MarkingNameIsEmpty,
                    "MarkingNotFound": admin_errors.MarkingNotFound,
                    "ReplaceMarkingPermissionDenied": admin_errors.ReplaceMarkingPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _AsyncMarkingClientRaw:
    def __init__(self, client: AsyncMarkingClient) -> None:
        def canonicalize(_: admin_models.CanonicalizeMarkingsResponse): ...
        def create(_: admin_models.Marking): ...
        def flatten(_: admin_models.FlattenMarkingExpressionsResponse): ...
        def get(_: admin_models.Marking): ...
        def get_batch(_: admin_models.GetMarkingsBatchResponse): ...
        def list(_: admin_models.ListMarkingsResponse): ...
        def parse_classifications(_: admin_models.ParseClassificationsResponse): ...
        def replace(_: admin_models.Marking): ...

        self.canonicalize = core.async_with_raw_response(canonicalize, client.canonicalize)
        self.create = core.async_with_raw_response(create, client.create)
        self.flatten = core.async_with_raw_response(flatten, client.flatten)
        self.get = core.async_with_raw_response(get, client.get)
        self.get_batch = core.async_with_raw_response(get_batch, client.get_batch)
        self.list = core.async_with_raw_response(list, client.list)
        self.parse_classifications = core.async_with_raw_response(
            parse_classifications, client.parse_classifications
        )
        self.replace = core.async_with_raw_response(replace, client.replace)


class _AsyncMarkingClientStreaming:
    def __init__(self, client: AsyncMarkingClient) -> None:
        def canonicalize(_: admin_models.CanonicalizeMarkingsResponse): ...
        def create(_: admin_models.Marking): ...
        def flatten(_: admin_models.FlattenMarkingExpressionsResponse): ...
        def get(_: admin_models.Marking): ...
        def get_batch(_: admin_models.GetMarkingsBatchResponse): ...
        def list(_: admin_models.ListMarkingsResponse): ...
        def parse_classifications(_: admin_models.ParseClassificationsResponse): ...
        def replace(_: admin_models.Marking): ...

        self.canonicalize = core.async_with_streaming_response(canonicalize, client.canonicalize)
        self.create = core.async_with_streaming_response(create, client.create)
        self.flatten = core.async_with_streaming_response(flatten, client.flatten)
        self.get = core.async_with_streaming_response(get, client.get)
        self.get_batch = core.async_with_streaming_response(get_batch, client.get_batch)
        self.list = core.async_with_streaming_response(list, client.list)
        self.parse_classifications = core.async_with_streaming_response(
            parse_classifications, client.parse_classifications
        )
        self.replace = core.async_with_streaming_response(replace, client.replace)
