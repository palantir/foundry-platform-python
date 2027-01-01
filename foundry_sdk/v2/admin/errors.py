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
from dataclasses import dataclass

import typing_extensions

from foundry_sdk import _core as core
from foundry_sdk import _errors as errors
from foundry_sdk.v2.admin import models as admin_models
from foundry_sdk.v2.core import models as core_models


class AddEnrollmentRoleAssignmentsPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not add the EnrollmentRoleAssignment."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    enrollmentRid: core_models.EnrollmentRid


@dataclass
class AddEnrollmentRoleAssignmentsPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["AddEnrollmentRoleAssignmentsPermissionDenied"]
    parameters: AddEnrollmentRoleAssignmentsPermissionDeniedParameters
    error_instance_id: str


class AddGroupMembersPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not add the GroupMember."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    groupId: core_models.GroupId


@dataclass
class AddGroupMembersPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["AddGroupMembersPermissionDenied"]
    parameters: AddGroupMembersPermissionDeniedParameters
    error_instance_id: str


class AddMarkingMembersPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not add the MarkingMember."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    markingId: core_models.MarkingId


@dataclass
class AddMarkingMembersPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["AddMarkingMembersPermissionDenied"]
    parameters: AddMarkingMembersPermissionDeniedParameters
    error_instance_id: str


class AddMarkingRoleAssignmentsPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not add the MarkingRoleAssignment."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    markingId: core_models.MarkingId


@dataclass
class AddMarkingRoleAssignmentsPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["AddMarkingRoleAssignmentsPermissionDenied"]
    parameters: AddMarkingRoleAssignmentsPermissionDeniedParameters
    error_instance_id: str


class AddOrganizationGuestMembersPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not add the OrganizationGuestMember."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    organizationRid: core_models.OrganizationRid


@dataclass
class AddOrganizationGuestMembersPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["AddOrganizationGuestMembersPermissionDenied"]
    parameters: AddOrganizationGuestMembersPermissionDeniedParameters
    error_instance_id: str


class AddOrganizationRoleAssignmentsPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not add the OrganizationRoleAssignment."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    organizationRid: core_models.OrganizationRid


@dataclass
class AddOrganizationRoleAssignmentsPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["AddOrganizationRoleAssignmentsPermissionDenied"]
    parameters: AddOrganizationRoleAssignmentsPermissionDeniedParameters
    error_instance_id: str


class AttributesNotEditableParameters(typing_extensions.TypedDict):
    """One or more attributes are not editable. Attributes prefixed with "multipass:" are reserved for internal use by Foundry and are not editable."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    attributeNames: typing.List[str]


@dataclass
class AttributesNotEditable(errors.BadRequestError):
    name: typing.Literal["AttributesNotEditable"]
    parameters: AttributesNotEditableParameters
    error_instance_id: str


class AuthenticationProviderNotFoundParameters(typing_extensions.TypedDict):
    """The given AuthenticationProvider could not be found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    enrollmentRid: core_models.EnrollmentRid
    authenticationProviderRid: admin_models.AuthenticationProviderRid


@dataclass
class AuthenticationProviderNotFound(errors.NotFoundError):
    name: typing.Literal["AuthenticationProviderNotFound"]
    parameters: AuthenticationProviderNotFoundParameters
    error_instance_id: str


class CannotReplaceProviderInfoForPrincipalInProtectedRealmParameters(typing_extensions.TypedDict):
    """Provider information for Principals in this Realm cannot be replaced."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    principalId: core_models.PrincipalId
    realm: core_models.Realm


@dataclass
class CannotReplaceProviderInfoForPrincipalInProtectedRealm(errors.BadRequestError):
    name: typing.Literal["CannotReplaceProviderInfoForPrincipalInProtectedRealm"]
    parameters: CannotReplaceProviderInfoForPrincipalInProtectedRealmParameters
    error_instance_id: str


class CanonicalizeMarkingsPermissionDeniedParameters(typing_extensions.TypedDict):
    """You do not have permission to view classification markings."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class CanonicalizeMarkingsPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["CanonicalizeMarkingsPermissionDenied"]
    parameters: CanonicalizeMarkingsPermissionDeniedParameters
    error_instance_id: str


class CbacBannerNotFoundParameters(typing_extensions.TypedDict):
    """The given CbacBanner could not be found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class CbacBannerNotFound(errors.NotFoundError):
    name: typing.Literal["CbacBannerNotFound"]
    parameters: CbacBannerNotFoundParameters
    error_instance_id: str


class CbacMarkingRestrictionsNotFoundParameters(typing_extensions.TypedDict):
    """The given CbacMarkingRestrictions could not be found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class CbacMarkingRestrictionsNotFound(errors.NotFoundError):
    name: typing.Literal["CbacMarkingRestrictionsNotFound"]
    parameters: CbacMarkingRestrictionsNotFoundParameters
    error_instance_id: str


class CbacUnavailableParameters(typing_extensions.TypedDict):
    """CBAC is not available."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class CbacUnavailable(errors.BadRequestError):
    name: typing.Literal["CbacUnavailable"]
    parameters: CbacUnavailableParameters
    error_instance_id: str


class CreateGroupPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not create the Group."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class CreateGroupPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["CreateGroupPermissionDenied"]
    parameters: CreateGroupPermissionDeniedParameters
    error_instance_id: str


class CreateMarkingCategoryMissingInitialAdminRoleParameters(typing_extensions.TypedDict):
    """At least one ADMINISTER role assignment must be provided when creating a marking category."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class CreateMarkingCategoryMissingInitialAdminRole(errors.BadRequestError):
    name: typing.Literal["CreateMarkingCategoryMissingInitialAdminRole"]
    parameters: CreateMarkingCategoryMissingInitialAdminRoleParameters
    error_instance_id: str


class CreateMarkingCategoryMissingOrganizationParameters(typing_extensions.TypedDict):
    """At least one organization must be provided when creating a marking category."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class CreateMarkingCategoryMissingOrganization(errors.BadRequestError):
    name: typing.Literal["CreateMarkingCategoryMissingOrganization"]
    parameters: CreateMarkingCategoryMissingOrganizationParameters
    error_instance_id: str


class CreateMarkingCategoryPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not create the MarkingCategory."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class CreateMarkingCategoryPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["CreateMarkingCategoryPermissionDenied"]
    parameters: CreateMarkingCategoryPermissionDeniedParameters
    error_instance_id: str


class CreateMarkingMissingInitialAdminRoleParameters(typing_extensions.TypedDict):
    """At least one ADMINISTER role assignment must be provided when creating a marking."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class CreateMarkingMissingInitialAdminRole(errors.BadRequestError):
    name: typing.Literal["CreateMarkingMissingInitialAdminRole"]
    parameters: CreateMarkingMissingInitialAdminRoleParameters
    error_instance_id: str


class CreateMarkingPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not create the Marking."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class CreateMarkingPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["CreateMarkingPermissionDenied"]
    parameters: CreateMarkingPermissionDeniedParameters
    error_instance_id: str


class CreateOrganizationMissingInitialAdminRoleParameters(typing_extensions.TypedDict):
    """At least one organization:administrator role grant must be provided when creating a organization."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class CreateOrganizationMissingInitialAdminRole(errors.BadRequestError):
    name: typing.Literal["CreateOrganizationMissingInitialAdminRole"]
    parameters: CreateOrganizationMissingInitialAdminRoleParameters
    error_instance_id: str


class CreateOrganizationPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not create the Organization."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class CreateOrganizationPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["CreateOrganizationPermissionDenied"]
    parameters: CreateOrganizationPermissionDeniedParameters
    error_instance_id: str


class DeleteGroupPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not delete the Group."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    groupId: core_models.GroupId


@dataclass
class DeleteGroupPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["DeleteGroupPermissionDenied"]
    parameters: DeleteGroupPermissionDeniedParameters
    error_instance_id: str


class DeleteUserPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not delete the User."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    userId: core_models.UserId


@dataclass
class DeleteUserPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["DeleteUserPermissionDenied"]
    parameters: DeleteUserPermissionDeniedParameters
    error_instance_id: str


class EnrollmentNotFoundParameters(typing_extensions.TypedDict):
    """The given Enrollment could not be found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    enrollmentRid: core_models.EnrollmentRid


@dataclass
class EnrollmentNotFound(errors.NotFoundError):
    name: typing.Literal["EnrollmentNotFound"]
    parameters: EnrollmentNotFoundParameters
    error_instance_id: str


class EnrollmentRoleNotFoundParameters(typing_extensions.TypedDict):
    """One of the provided role IDs was not found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class EnrollmentRoleNotFound(errors.NotFoundError):
    name: typing.Literal["EnrollmentRoleNotFound"]
    parameters: EnrollmentRoleNotFoundParameters
    error_instance_id: str


class ExpirationForTransitiveGroupMembersNotSupportedParameters(typing_extensions.TypedDict):
    """You cannot pass includeExpirations if transitive is true."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class ExpirationForTransitiveGroupMembersNotSupported(errors.BadRequestError):
    name: typing.Literal["ExpirationForTransitiveGroupMembersNotSupported"]
    parameters: ExpirationForTransitiveGroupMembersNotSupportedParameters
    error_instance_id: str


class FlattenMarkingExpressionsBatchLimitExceededParameters(typing_extensions.TypedDict):
    """Cannot flatten more than 1,000 marking expressions in one request."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    maximumMarkingExpressionCount: int
    """The maximum number of marking expressions allowed in one request."""

    providedMarkingExpressionCount: int
    """The number of marking expressions in the request."""


@dataclass
class FlattenMarkingExpressionsBatchLimitExceeded(errors.BadRequestError):
    name: typing.Literal["FlattenMarkingExpressionsBatchLimitExceeded"]
    parameters: FlattenMarkingExpressionsBatchLimitExceededParameters
    error_instance_id: str


class FlattenMarkingExpressionsPermissionDeniedParameters(typing_extensions.TypedDict):
    """You do not have permission to view one or more of the supplied markings."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    markingIds: typing.List[core_models.MarkingId]


@dataclass
class FlattenMarkingExpressionsPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["FlattenMarkingExpressionsPermissionDenied"]
    parameters: FlattenMarkingExpressionsPermissionDeniedParameters
    error_instance_id: str


class GetCbacBannerPermissionDeniedParameters(typing_extensions.TypedDict):
    """The provided token does not have permission to get the CBAC banner for the markings."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    markingIds: typing.List[core_models.MarkingId]


@dataclass
class GetCbacBannerPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["GetCbacBannerPermissionDenied"]
    parameters: GetCbacBannerPermissionDeniedParameters
    error_instance_id: str


class GetCbacMarkingRestrictionInfoPermissionDeniedParameters(typing_extensions.TypedDict):
    """The provided token does not have permission to get the CBAC marking restrictions for the markings."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    markingIds: typing.List[core_models.MarkingId]


@dataclass
class GetCbacMarkingRestrictionInfoPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["GetCbacMarkingRestrictionInfoPermissionDenied"]
    parameters: GetCbacMarkingRestrictionInfoPermissionDeniedParameters
    error_instance_id: str


class GetCurrentEnrollmentPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not getCurrent the Enrollment."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class GetCurrentEnrollmentPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["GetCurrentEnrollmentPermissionDenied"]
    parameters: GetCurrentEnrollmentPermissionDeniedParameters
    error_instance_id: str


class GetCurrentUserPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not getCurrent the User."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class GetCurrentUserPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["GetCurrentUserPermissionDenied"]
    parameters: GetCurrentUserPermissionDeniedParameters
    error_instance_id: str


class GetForResourcesPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not getForResources the CbacBanner."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class GetForResourcesPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["GetForResourcesPermissionDenied"]
    parameters: GetForResourcesPermissionDeniedParameters
    error_instance_id: str


class GetGroupProviderInfoPermissionDeniedParameters(typing_extensions.TypedDict):
    """The provided token does not have permission to view the provider information for the given group."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    groupId: core_models.GroupId


@dataclass
class GetGroupProviderInfoPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["GetGroupProviderInfoPermissionDenied"]
    parameters: GetGroupProviderInfoPermissionDeniedParameters
    error_instance_id: str


class GetMarkingCategoryPermissionDeniedParameters(typing_extensions.TypedDict):
    """The provided token does not have permission to view the marking category."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    markingCategoryId: admin_models.MarkingCategoryId


@dataclass
class GetMarkingCategoryPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["GetMarkingCategoryPermissionDenied"]
    parameters: GetMarkingCategoryPermissionDeniedParameters
    error_instance_id: str


class GetMarkingPermissionDeniedParameters(typing_extensions.TypedDict):
    """The provided token does not have permission to view the marking."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    markingId: core_models.MarkingId


@dataclass
class GetMarkingPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["GetMarkingPermissionDenied"]
    parameters: GetMarkingPermissionDeniedParameters
    error_instance_id: str


class GetMarkingsUserPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not getMarkings the User."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    userId: core_models.UserId


@dataclass
class GetMarkingsUserPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["GetMarkingsUserPermissionDenied"]
    parameters: GetMarkingsUserPermissionDeniedParameters
    error_instance_id: str


class GetProfilePictureOfUserPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not profilePicture the User."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    userId: core_models.UserId


@dataclass
class GetProfilePictureOfUserPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["GetProfilePictureOfUserPermissionDenied"]
    parameters: GetProfilePictureOfUserPermissionDeniedParameters
    error_instance_id: str


class GetUserProviderInfoPermissionDeniedParameters(typing_extensions.TypedDict):
    """The provided token does not have permission to view the provider information for the given user."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    userId: core_models.UserId


@dataclass
class GetUserProviderInfoPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["GetUserProviderInfoPermissionDenied"]
    parameters: GetUserProviderInfoPermissionDeniedParameters
    error_instance_id: str


class GroupMembershipExpirationPolicyNotFoundParameters(typing_extensions.TypedDict):
    """The given GroupMembershipExpirationPolicy could not be found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    groupId: core_models.GroupId


@dataclass
class GroupMembershipExpirationPolicyNotFound(errors.NotFoundError):
    name: typing.Literal["GroupMembershipExpirationPolicyNotFound"]
    parameters: GroupMembershipExpirationPolicyNotFoundParameters
    error_instance_id: str


class GroupNameAlreadyExistsParameters(typing_extensions.TypedDict):
    """A group with this name already exists"""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    groupName: str


@dataclass
class GroupNameAlreadyExists(errors.BadRequestError):
    name: typing.Literal["GroupNameAlreadyExists"]
    parameters: GroupNameAlreadyExistsParameters
    error_instance_id: str


class GroupNotFoundParameters(typing_extensions.TypedDict):
    """The given Group could not be found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    groupId: core_models.GroupId


@dataclass
class GroupNotFound(errors.NotFoundError):
    name: typing.Literal["GroupNotFound"]
    parameters: GroupNotFoundParameters
    error_instance_id: str


class GroupProviderInfoNotFoundParameters(typing_extensions.TypedDict):
    """The given GroupProviderInfo could not be found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    groupId: core_models.GroupId


@dataclass
class GroupProviderInfoNotFound(errors.NotFoundError):
    name: typing.Literal["GroupProviderInfoNotFound"]
    parameters: GroupProviderInfoNotFoundParameters
    error_instance_id: str


class InvalidGroupMembershipExpirationParameters(typing_extensions.TypedDict):
    """The member expiration you provided does not conform to the Group's requirements for member expirations."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    groupId: core_models.GroupId
    earliestExpiration: core.AwareDatetime
    maximumDuration: typing_extensions.NotRequired[core_models.DurationSeconds]
    maximumValue: typing_extensions.NotRequired[admin_models.GroupMembershipExpiration]


@dataclass
class InvalidGroupMembershipExpiration(errors.BadRequestError):
    name: typing.Literal["InvalidGroupMembershipExpiration"]
    parameters: InvalidGroupMembershipExpirationParameters
    error_instance_id: str


class InvalidGroupOrganizationsParameters(typing_extensions.TypedDict):
    """At least one Organization RID must be provided for a group"""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class InvalidGroupOrganizations(errors.BadRequestError):
    name: typing.Literal["InvalidGroupOrganizations"]
    parameters: InvalidGroupOrganizationsParameters
    error_instance_id: str


class InvalidHostNameParameters(typing_extensions.TypedDict):
    """The provided hostname must be a valid domain name. The only allowed characters are letters, numbers, periods, and hyphens."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    invalidHostName: str


@dataclass
class InvalidHostName(errors.BadRequestError):
    name: typing.Literal["InvalidHostName"]
    parameters: InvalidHostNameParameters
    error_instance_id: str


class InvalidProfilePictureParameters(typing_extensions.TypedDict):
    """The user's profile picture is not a valid image"""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    userId: core_models.UserId


@dataclass
class InvalidProfilePicture(errors.BadRequestError):
    name: typing.Literal["InvalidProfilePicture"]
    parameters: InvalidProfilePictureParameters
    error_instance_id: str


class ListAvailableRolesOrganizationPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not listAvailableRoles the Organization."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    organizationRid: core_models.OrganizationRid


@dataclass
class ListAvailableRolesOrganizationPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ListAvailableRolesOrganizationPermissionDenied"]
    parameters: ListAvailableRolesOrganizationPermissionDeniedParameters
    error_instance_id: str


class ListCurrentGroupsPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not listCurrent the Group."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class ListCurrentGroupsPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ListCurrentGroupsPermissionDenied"]
    parameters: ListCurrentGroupsPermissionDeniedParameters
    error_instance_id: str


class ListEnrollmentRoleAssignmentsPermissionDeniedParameters(typing_extensions.TypedDict):
    """The provided token does not have permission to list assigned roles for this enrollment."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    enrollmentRid: core_models.EnrollmentRid


@dataclass
class ListEnrollmentRoleAssignmentsPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ListEnrollmentRoleAssignmentsPermissionDenied"]
    parameters: ListEnrollmentRoleAssignmentsPermissionDeniedParameters
    error_instance_id: str


class ListGroupMembersPermissionDeniedParameters(typing_extensions.TypedDict):
    """The provided token does not have permission to view the members of the given group."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    groupId: core_models.GroupId


@dataclass
class ListGroupMembersPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ListGroupMembersPermissionDenied"]
    parameters: ListGroupMembersPermissionDeniedParameters
    error_instance_id: str


class ListHostsPermissionDeniedParameters(typing_extensions.TypedDict):
    """You do not have permission to list hosts for this enrollment"""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    enrollmentRid: core_models.EnrollmentRid


@dataclass
class ListHostsPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ListHostsPermissionDenied"]
    parameters: ListHostsPermissionDeniedParameters
    error_instance_id: str


class ListMarkingMembersPermissionDeniedParameters(typing_extensions.TypedDict):
    """The provided token does not have permission to list the members of this marking."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    markingId: core_models.MarkingId


@dataclass
class ListMarkingMembersPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ListMarkingMembersPermissionDenied"]
    parameters: ListMarkingMembersPermissionDeniedParameters
    error_instance_id: str


class ListMarkingRoleAssignmentsPermissionDeniedParameters(typing_extensions.TypedDict):
    """The provided token does not have permission to list assigned roles for this marking."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    markingId: core_models.MarkingId


@dataclass
class ListMarkingRoleAssignmentsPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ListMarkingRoleAssignmentsPermissionDenied"]
    parameters: ListMarkingRoleAssignmentsPermissionDeniedParameters
    error_instance_id: str


class ListOrganizationGuestMembersPermissionDeniedParameters(typing_extensions.TypedDict):
    """The provided token does not have permission to list guest members for this organization."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    organizationRid: core_models.OrganizationRid


@dataclass
class ListOrganizationGuestMembersPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ListOrganizationGuestMembersPermissionDenied"]
    parameters: ListOrganizationGuestMembersPermissionDeniedParameters
    error_instance_id: str


class ListOrganizationRoleAssignmentsPermissionDeniedParameters(typing_extensions.TypedDict):
    """The provided token does not have permission to list assigned roles for this organization."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    organizationRid: core_models.OrganizationRid


@dataclass
class ListOrganizationRoleAssignmentsPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ListOrganizationRoleAssignmentsPermissionDenied"]
    parameters: ListOrganizationRoleAssignmentsPermissionDeniedParameters
    error_instance_id: str


class MarkingCategoryNotFoundParameters(typing_extensions.TypedDict):
    """The given MarkingCategory could not be found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    markingCategoryId: admin_models.MarkingCategoryId


@dataclass
class MarkingCategoryNotFound(errors.NotFoundError):
    name: typing.Literal["MarkingCategoryNotFound"]
    parameters: MarkingCategoryNotFoundParameters
    error_instance_id: str


class MarkingNameInCategoryAlreadyExistsParameters(typing_extensions.TypedDict):
    """A marking with the same name already exists in the category."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    displayName: str
    categoryId: admin_models.MarkingCategoryId


@dataclass
class MarkingNameInCategoryAlreadyExists(errors.BadRequestError):
    name: typing.Literal["MarkingNameInCategoryAlreadyExists"]
    parameters: MarkingNameInCategoryAlreadyExistsParameters
    error_instance_id: str


class MarkingNameIsEmptyParameters(typing_extensions.TypedDict):
    """The marking name is empty."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class MarkingNameIsEmpty(errors.BadRequestError):
    name: typing.Literal["MarkingNameIsEmpty"]
    parameters: MarkingNameIsEmptyParameters
    error_instance_id: str


class MarkingNotFoundParameters(typing_extensions.TypedDict):
    """The given Marking could not be found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    markingId: core_models.MarkingId


@dataclass
class MarkingNotFound(errors.NotFoundError):
    name: typing.Literal["MarkingNotFound"]
    parameters: MarkingNotFoundParameters
    error_instance_id: str


class OrganizationMarkingAdministerRoleNotSupportedParameters(typing_extensions.TypedDict):
    """
    The ADMINISTER role on Organization markings cannot be managed through the Marking Role Assignments
    endpoints. To manage administrator roles for an Organization, use the Organization Role Assignment endpoints
    instead.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    markingId: core_models.MarkingId
    organizationRid: core_models.OrganizationRid


@dataclass
class OrganizationMarkingAdministerRoleNotSupported(errors.BadRequestError):
    name: typing.Literal["OrganizationMarkingAdministerRoleNotSupported"]
    parameters: OrganizationMarkingAdministerRoleNotSupportedParameters
    error_instance_id: str


class OrganizationNameAlreadyExistsParameters(typing_extensions.TypedDict):
    """An organization with the same name already exists."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    displayName: str


@dataclass
class OrganizationNameAlreadyExists(errors.BadRequestError):
    name: typing.Literal["OrganizationNameAlreadyExists"]
    parameters: OrganizationNameAlreadyExistsParameters
    error_instance_id: str


class OrganizationNotFoundParameters(typing_extensions.TypedDict):
    """The given Organization could not be found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    organizationRid: core_models.OrganizationRid


@dataclass
class OrganizationNotFound(errors.NotFoundError):
    name: typing.Literal["OrganizationNotFound"]
    parameters: OrganizationNotFoundParameters
    error_instance_id: str


class ParseClassificationsPermissionDeniedParameters(typing_extensions.TypedDict):
    """The provided token does not have permission to parse the given classification strings."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    classificationStrings: typing.List[str]


@dataclass
class ParseClassificationsPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ParseClassificationsPermissionDenied"]
    parameters: ParseClassificationsPermissionDeniedParameters
    error_instance_id: str


class PreregisterGroupPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not preregisterGroup the AuthenticationProvider."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    enrollmentRid: core_models.EnrollmentRid
    authenticationProviderRid: admin_models.AuthenticationProviderRid


@dataclass
class PreregisterGroupPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["PreregisterGroupPermissionDenied"]
    parameters: PreregisterGroupPermissionDeniedParameters
    error_instance_id: str


class PreregisterUserPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not preregisterUser the AuthenticationProvider."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    enrollmentRid: core_models.EnrollmentRid
    authenticationProviderRid: admin_models.AuthenticationProviderRid


@dataclass
class PreregisterUserPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["PreregisterUserPermissionDenied"]
    parameters: PreregisterUserPermissionDeniedParameters
    error_instance_id: str


class PrincipalNotFoundParameters(typing_extensions.TypedDict):
    """A principal (User or Group) with the given PrincipalId could not be found"""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    principalId: core_models.PrincipalId


@dataclass
class PrincipalNotFound(errors.NotFoundError):
    name: typing.Literal["PrincipalNotFound"]
    parameters: PrincipalNotFoundParameters
    error_instance_id: str


class ProfilePictureNotFoundParameters(typing_extensions.TypedDict):
    """The user has not set a profile picture"""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    userId: core_models.UserId


@dataclass
class ProfilePictureNotFound(errors.NotFoundError):
    name: typing.Literal["ProfilePictureNotFound"]
    parameters: ProfilePictureNotFoundParameters
    error_instance_id: str


class ProfileServiceNotPresentParameters(typing_extensions.TypedDict):
    """The Profile service is unexpectedly not present."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class ProfileServiceNotPresent(errors.InternalServerError):
    name: typing.Literal["ProfileServiceNotPresent"]
    parameters: ProfileServiceNotPresentParameters
    error_instance_id: str


class RemoveEnrollmentRoleAssignmentsPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not remove the EnrollmentRoleAssignment."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    enrollmentRid: core_models.EnrollmentRid


@dataclass
class RemoveEnrollmentRoleAssignmentsPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["RemoveEnrollmentRoleAssignmentsPermissionDenied"]
    parameters: RemoveEnrollmentRoleAssignmentsPermissionDeniedParameters
    error_instance_id: str


class RemoveGroupMembersPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not remove the GroupMember."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    groupId: core_models.GroupId


@dataclass
class RemoveGroupMembersPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["RemoveGroupMembersPermissionDenied"]
    parameters: RemoveGroupMembersPermissionDeniedParameters
    error_instance_id: str


class RemoveMarkingMembersPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not remove the MarkingMember."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    markingId: core_models.MarkingId


@dataclass
class RemoveMarkingMembersPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["RemoveMarkingMembersPermissionDenied"]
    parameters: RemoveMarkingMembersPermissionDeniedParameters
    error_instance_id: str


class RemoveMarkingRoleAssignmentsPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not remove the MarkingRoleAssignment."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    markingId: core_models.MarkingId


@dataclass
class RemoveMarkingRoleAssignmentsPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["RemoveMarkingRoleAssignmentsPermissionDenied"]
    parameters: RemoveMarkingRoleAssignmentsPermissionDeniedParameters
    error_instance_id: str


class RemoveMarkingRoleAssignmentsRemoveAllAdministratorsNotAllowedParameters(
    typing_extensions.TypedDict
):
    """You cannot remove all administrators from a marking."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    markingId: core_models.MarkingId
    currentAdministrators: typing.List[core_models.PrincipalId]


@dataclass
class RemoveMarkingRoleAssignmentsRemoveAllAdministratorsNotAllowed(errors.BadRequestError):
    name: typing.Literal["RemoveMarkingRoleAssignmentsRemoveAllAdministratorsNotAllowed"]
    parameters: RemoveMarkingRoleAssignmentsRemoveAllAdministratorsNotAllowedParameters
    error_instance_id: str


class RemoveOrganizationGuestMembersPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not remove the OrganizationGuestMember."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    organizationRid: core_models.OrganizationRid


@dataclass
class RemoveOrganizationGuestMembersPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["RemoveOrganizationGuestMembersPermissionDenied"]
    parameters: RemoveOrganizationGuestMembersPermissionDeniedParameters
    error_instance_id: str


class RemoveOrganizationRoleAssignmentsPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not remove the OrganizationRoleAssignment."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    organizationRid: core_models.OrganizationRid


@dataclass
class RemoveOrganizationRoleAssignmentsPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["RemoveOrganizationRoleAssignmentsPermissionDenied"]
    parameters: RemoveOrganizationRoleAssignmentsPermissionDeniedParameters
    error_instance_id: str


class ReplaceGroupMembershipExpirationPolicyPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not replace the GroupMembershipExpirationPolicy."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    groupId: core_models.GroupId


@dataclass
class ReplaceGroupMembershipExpirationPolicyPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ReplaceGroupMembershipExpirationPolicyPermissionDenied"]
    parameters: ReplaceGroupMembershipExpirationPolicyPermissionDeniedParameters
    error_instance_id: str


class ReplaceGroupPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not replace the Group."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    groupId: core_models.GroupId


@dataclass
class ReplaceGroupPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ReplaceGroupPermissionDenied"]
    parameters: ReplaceGroupPermissionDeniedParameters
    error_instance_id: str


class ReplaceGroupProviderInfoPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not replace the GroupProviderInfo."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    groupId: core_models.GroupId


@dataclass
class ReplaceGroupProviderInfoPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ReplaceGroupProviderInfoPermissionDenied"]
    parameters: ReplaceGroupProviderInfoPermissionDeniedParameters
    error_instance_id: str


class ReplaceMarkingCategoryPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not replace the MarkingCategory."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    markingCategoryId: admin_models.MarkingCategoryId


@dataclass
class ReplaceMarkingCategoryPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ReplaceMarkingCategoryPermissionDenied"]
    parameters: ReplaceMarkingCategoryPermissionDeniedParameters
    error_instance_id: str


class ReplaceMarkingPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not replace the Marking."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    markingId: core_models.MarkingId


@dataclass
class ReplaceMarkingPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ReplaceMarkingPermissionDenied"]
    parameters: ReplaceMarkingPermissionDeniedParameters
    error_instance_id: str


class ReplaceOrganizationPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not replace the Organization."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    organizationRid: core_models.OrganizationRid


@dataclass
class ReplaceOrganizationPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ReplaceOrganizationPermissionDenied"]
    parameters: ReplaceOrganizationPermissionDeniedParameters
    error_instance_id: str


class ReplaceUserProviderInfoPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not replace the UserProviderInfo."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    userId: core_models.UserId


@dataclass
class ReplaceUserProviderInfoPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ReplaceUserProviderInfoPermissionDenied"]
    parameters: ReplaceUserProviderInfoPermissionDeniedParameters
    error_instance_id: str


class RevokeAllTokensUserPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not revokeAllTokens the User."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    userId: core_models.UserId


@dataclass
class RevokeAllTokensUserPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["RevokeAllTokensUserPermissionDenied"]
    parameters: RevokeAllTokensUserPermissionDeniedParameters
    error_instance_id: str


class RoleNotFoundParameters(typing_extensions.TypedDict):
    """The given Role could not be found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    roleId: core_models.RoleId


@dataclass
class RoleNotFound(errors.NotFoundError):
    name: typing.Literal["RoleNotFound"]
    parameters: RoleNotFoundParameters
    error_instance_id: str


class SearchGroupsPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not search the Group."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class SearchGroupsPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["SearchGroupsPermissionDenied"]
    parameters: SearchGroupsPermissionDeniedParameters
    error_instance_id: str


class SearchUsersPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not search the User."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class SearchUsersPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["SearchUsersPermissionDenied"]
    parameters: SearchUsersPermissionDeniedParameters
    error_instance_id: str


class UnknownClassificationBannerDisplayTypeParameters(typing_extensions.TypedDict):
    """The provided classification banner display type is not recognized."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    displayType: str


@dataclass
class UnknownClassificationBannerDisplayType(errors.BadRequestError):
    name: typing.Literal["UnknownClassificationBannerDisplayType"]
    parameters: UnknownClassificationBannerDisplayTypeParameters
    error_instance_id: str


class UnknownMarkingRoleFilterParameters(typing_extensions.TypedDict):
    """The provided marking role filter is not recognized."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    markingRoleFilter: str


@dataclass
class UnknownMarkingRoleFilter(errors.BadRequestError):
    name: typing.Literal["UnknownMarkingRoleFilter"]
    parameters: UnknownMarkingRoleFilterParameters
    error_instance_id: str


class UnknownMarkingTypeParameters(typing_extensions.TypedDict):
    """The provided marking type is not recognized."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    markingType: str


@dataclass
class UnknownMarkingType(errors.BadRequestError):
    name: typing.Literal["UnknownMarkingType"]
    parameters: UnknownMarkingTypeParameters
    error_instance_id: str


class UserDeletedParameters(typing_extensions.TypedDict):
    """The user is deleted."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    principalId: core_models.UserId


@dataclass
class UserDeleted(errors.BadRequestError):
    name: typing.Literal["UserDeleted"]
    parameters: UserDeletedParameters
    error_instance_id: str


class UserIsActiveParameters(typing_extensions.TypedDict):
    """The user is an active user."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    principalId: core_models.UserId


@dataclass
class UserIsActive(errors.BadRequestError):
    name: typing.Literal["UserIsActive"]
    parameters: UserIsActiveParameters
    error_instance_id: str


class UserNotFoundParameters(typing_extensions.TypedDict):
    """The given User could not be found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    userId: core_models.UserId


@dataclass
class UserNotFound(errors.NotFoundError):
    name: typing.Literal["UserNotFound"]
    parameters: UserNotFoundParameters
    error_instance_id: str


class UserProviderInfoNotFoundParameters(typing_extensions.TypedDict):
    """The given UserProviderInfo could not be found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    userId: core_models.UserId


@dataclass
class UserProviderInfoNotFound(errors.NotFoundError):
    name: typing.Literal["UserProviderInfoNotFound"]
    parameters: UserProviderInfoNotFoundParameters
    error_instance_id: str


__all__ = [
    "AddEnrollmentRoleAssignmentsPermissionDenied",
    "AddGroupMembersPermissionDenied",
    "AddMarkingMembersPermissionDenied",
    "AddMarkingRoleAssignmentsPermissionDenied",
    "AddOrganizationGuestMembersPermissionDenied",
    "AddOrganizationRoleAssignmentsPermissionDenied",
    "AttributesNotEditable",
    "AuthenticationProviderNotFound",
    "CannotReplaceProviderInfoForPrincipalInProtectedRealm",
    "CanonicalizeMarkingsPermissionDenied",
    "CbacBannerNotFound",
    "CbacMarkingRestrictionsNotFound",
    "CbacUnavailable",
    "CreateGroupPermissionDenied",
    "CreateMarkingCategoryMissingInitialAdminRole",
    "CreateMarkingCategoryMissingOrganization",
    "CreateMarkingCategoryPermissionDenied",
    "CreateMarkingMissingInitialAdminRole",
    "CreateMarkingPermissionDenied",
    "CreateOrganizationMissingInitialAdminRole",
    "CreateOrganizationPermissionDenied",
    "DeleteGroupPermissionDenied",
    "DeleteUserPermissionDenied",
    "EnrollmentNotFound",
    "EnrollmentRoleNotFound",
    "ExpirationForTransitiveGroupMembersNotSupported",
    "FlattenMarkingExpressionsBatchLimitExceeded",
    "FlattenMarkingExpressionsPermissionDenied",
    "GetCbacBannerPermissionDenied",
    "GetCbacMarkingRestrictionInfoPermissionDenied",
    "GetCurrentEnrollmentPermissionDenied",
    "GetCurrentUserPermissionDenied",
    "GetForResourcesPermissionDenied",
    "GetGroupProviderInfoPermissionDenied",
    "GetMarkingCategoryPermissionDenied",
    "GetMarkingPermissionDenied",
    "GetMarkingsUserPermissionDenied",
    "GetProfilePictureOfUserPermissionDenied",
    "GetUserProviderInfoPermissionDenied",
    "GroupMembershipExpirationPolicyNotFound",
    "GroupNameAlreadyExists",
    "GroupNotFound",
    "GroupProviderInfoNotFound",
    "InvalidGroupMembershipExpiration",
    "InvalidGroupOrganizations",
    "InvalidHostName",
    "InvalidProfilePicture",
    "ListAvailableRolesOrganizationPermissionDenied",
    "ListCurrentGroupsPermissionDenied",
    "ListEnrollmentRoleAssignmentsPermissionDenied",
    "ListGroupMembersPermissionDenied",
    "ListHostsPermissionDenied",
    "ListMarkingMembersPermissionDenied",
    "ListMarkingRoleAssignmentsPermissionDenied",
    "ListOrganizationGuestMembersPermissionDenied",
    "ListOrganizationRoleAssignmentsPermissionDenied",
    "MarkingCategoryNotFound",
    "MarkingNameInCategoryAlreadyExists",
    "MarkingNameIsEmpty",
    "MarkingNotFound",
    "OrganizationMarkingAdministerRoleNotSupported",
    "OrganizationNameAlreadyExists",
    "OrganizationNotFound",
    "ParseClassificationsPermissionDenied",
    "PreregisterGroupPermissionDenied",
    "PreregisterUserPermissionDenied",
    "PrincipalNotFound",
    "ProfilePictureNotFound",
    "ProfileServiceNotPresent",
    "RemoveEnrollmentRoleAssignmentsPermissionDenied",
    "RemoveGroupMembersPermissionDenied",
    "RemoveMarkingMembersPermissionDenied",
    "RemoveMarkingRoleAssignmentsPermissionDenied",
    "RemoveMarkingRoleAssignmentsRemoveAllAdministratorsNotAllowed",
    "RemoveOrganizationGuestMembersPermissionDenied",
    "RemoveOrganizationRoleAssignmentsPermissionDenied",
    "ReplaceGroupMembershipExpirationPolicyPermissionDenied",
    "ReplaceGroupPermissionDenied",
    "ReplaceGroupProviderInfoPermissionDenied",
    "ReplaceMarkingCategoryPermissionDenied",
    "ReplaceMarkingPermissionDenied",
    "ReplaceOrganizationPermissionDenied",
    "ReplaceUserProviderInfoPermissionDenied",
    "RevokeAllTokensUserPermissionDenied",
    "RoleNotFound",
    "SearchGroupsPermissionDenied",
    "SearchUsersPermissionDenied",
    "UnknownClassificationBannerDisplayType",
    "UnknownMarkingRoleFilter",
    "UnknownMarkingType",
    "UserDeleted",
    "UserIsActive",
    "UserNotFound",
    "UserProviderInfoNotFound",
]
