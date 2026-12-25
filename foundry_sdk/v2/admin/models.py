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

import typing

import pydantic
import typing_extensions

from foundry_sdk import _core as core
from foundry_sdk.v2.core import models as core_models


class AddEnrollmentRoleAssignmentsRequest(core.ModelBase):
    """AddEnrollmentRoleAssignmentsRequest"""

    role_assignments: typing.List[core_models.RoleAssignmentUpdate] = pydantic.Field(alias=str("roleAssignments"))  # type: ignore[literal-required]


class AddGroupMembersRequest(core.ModelBase):
    """AddGroupMembersRequest"""

    principal_ids: typing.List[core_models.PrincipalId] = pydantic.Field(alias=str("principalIds"))  # type: ignore[literal-required]
    expiration: typing.Optional[GroupMembershipExpiration] = None


class AddMarkingMembersRequest(core.ModelBase):
    """AddMarkingMembersRequest"""

    principal_ids: typing.List[core_models.PrincipalId] = pydantic.Field(alias=str("principalIds"))  # type: ignore[literal-required]


class AddMarkingRoleAssignmentsRequest(core.ModelBase):
    """AddMarkingRoleAssignmentsRequest"""

    role_assignments: typing.List[MarkingRoleUpdate] = pydantic.Field(alias=str("roleAssignments"))  # type: ignore[literal-required]


class AddOrganizationGuestMembersRequest(core.ModelBase):
    """AddOrganizationGuestMembersRequest"""

    principal_ids: typing.List[core_models.PrincipalId] = pydantic.Field(alias=str("principalIds"))  # type: ignore[literal-required]


class AddOrganizationRoleAssignmentsRequest(core.ModelBase):
    """AddOrganizationRoleAssignmentsRequest"""

    role_assignments: typing.List[core_models.RoleAssignmentUpdate] = pydantic.Field(alias=str("roleAssignments"))  # type: ignore[literal-required]


AttributeName: typing_extensions.TypeAlias = str
"""AttributeName"""


AttributeValue: typing_extensions.TypeAlias = str
"""AttributeValue"""


AttributeValues: typing_extensions.TypeAlias = typing.List["AttributeValue"]
"""AttributeValues"""


AuthenticationProtocol: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union["SamlAuthenticationProtocol", "OidcAuthenticationProtocol"],
    pydantic.Field(discriminator="type"),
]
"""AuthenticationProtocol"""


class AuthenticationProvider(core.ModelBase):
    """AuthenticationProvider"""

    rid: AuthenticationProviderRid
    name: AuthenticationProviderName
    realm: core_models.Realm
    enabled: AuthenticationProviderEnabled
    """Whether users can log in using this provider."""

    supported_hosts: typing.List[HostName] = pydantic.Field(alias=str("supportedHosts"))  # type: ignore[literal-required]
    """This provider can only be utilized from these hosts."""

    supported_username_patterns: typing.List[str] = pydantic.Field(alias=str("supportedUsernamePatterns"))  # type: ignore[literal-required]
    """Users who enter usernames that match these patterns will be redirected to this authentication provider."""

    protocol: AuthenticationProtocol


AuthenticationProviderEnabled: typing_extensions.TypeAlias = bool
"""Whether users can log in using this provider."""


AuthenticationProviderName: typing_extensions.TypeAlias = str
"""AuthenticationProviderName"""


AuthenticationProviderRid: typing_extensions.TypeAlias = core.RID
"""AuthenticationProviderRid"""


class CanonicalizeMarkingsRequest(core.ModelBase):
    """CanonicalizeMarkingsRequest"""

    marking_ids: typing.List[core_models.MarkingId] = pydantic.Field(alias=str("markingIds"))  # type: ignore[literal-required]
    """The marking IDs to canonicalize."""


class CanonicalizeMarkingsResponse(core.ModelBase):
    """CanonicalizeMarkingsResponse"""

    marking_ids: typing.List[core_models.MarkingId] = pydantic.Field(alias=str("markingIds"))  # type: ignore[literal-required]
    """The CBAC marking IDs after applying the classification rules."""


class CbacBanner(core.ModelBase):
    """CbacBanner"""

    classification_string: CbacBannerClassificationString = pydantic.Field(alias=str("classificationString"))  # type: ignore[literal-required]
    """The formatted classification string for the requested markings and display type."""

    markings: typing.List[core_models.MarkingId]
    """
    The marking IDs that the banner represents, with duplicates removed. Marking IDs that the current
    CBAC configuration does not recognize are omitted. The order is unspecified.
    """

    text_color: core_models.Color = pydantic.Field(alias=str("textColor"))  # type: ignore[literal-required]
    """The color to use for the banner text."""

    background_colors: typing.List[core_models.Color] = pydantic.Field(alias=str("backgroundColors"))  # type: ignore[literal-required]
    """
    The background colors to use when displaying the banner. The list currently contains a single color,
    which should be used as a solid background. If more than one color is returned, use the first.
    """


CbacBannerClassificationString: typing_extensions.TypeAlias = str
"""The formatted classification string for the requested markings and display type."""


class CbacMarkingRestrictions(core.ModelBase):
    """CbacMarkingRestrictions"""

    disallowed_markings: typing.List[core_models.MarkingId] = pydantic.Field(alias=str("disallowedMarkings"))  # type: ignore[literal-required]
    """Markings that cannot appear in conjunction with the provided markings. This includes all such markings, not just those present in the provided set."""

    implied_markings: typing.List[core_models.MarkingId] = pydantic.Field(alias=str("impliedMarkings"))  # type: ignore[literal-required]
    """Markings that are automatically granted when a user has membership in any of the provided markings."""

    required_markings: typing.List[typing.List[core_models.MarkingId]] = pydantic.Field(alias=str("requiredMarkings"))  # type: ignore[literal-required]
    """Markings that must appear in conjunction with the provided markings. Each list contains the requirements for one of the provided markings, and at least one marking from each must be included in the provided markingIds to constitute a valid classification."""

    user_satisfies_markings: CbacMarkingRestrictionsUserSatisfiesMarkings = pydantic.Field(alias=str("userSatisfiesMarkings"))  # type: ignore[literal-required]
    """True if the current user satisfies the provided markings. The user must be a member of all conjunctive markings. The provided disjunctive markings are grouped by category, and the user must be a member of at least one marking in each group."""

    is_valid: CbacMarkingRestrictionsIsValid = pydantic.Field(alias=str("isValid"))  # type: ignore[literal-required]
    """True if the provided markings constitute a valid classification, containing no disallowed markings and satisfying all required marking constraints."""


CbacMarkingRestrictionsIsValid: typing_extensions.TypeAlias = bool
"""True if the provided markings constitute a valid classification, containing no disallowed markings and satisfying all required marking constraints."""


CbacMarkingRestrictionsUserSatisfiesMarkings: typing_extensions.TypeAlias = bool
"""True if the current user satisfies the provided markings. The user must be a member of all conjunctive markings. The provided disjunctive markings are grouped by category, and the user must be a member of at least one marking in each group."""


class CertificateInfo(core.ModelBase):
    """CertificateInfo"""

    pem_certificate: str = pydantic.Field(alias=str("pemCertificate"))  # type: ignore[literal-required]
    """The certificate, in PEM format."""

    common_name: typing.Optional[str] = pydantic.Field(alias=str("commonName"), default=None)  # type: ignore[literal-required]
    expiry_date: core.AwareDatetime = pydantic.Field(alias=str("expiryDate"))  # type: ignore[literal-required]
    usage_type: CertificateUsageType = pydantic.Field(alias=str("usageType"))  # type: ignore[literal-required]


CertificateUsageType: typing_extensions.TypeAlias = typing.Literal[
    "ENCRYPTION", "SIGNING", "UNSPECIFIED"
]
"""CertificateUsageType"""


ClassificationBannerDisplayType: typing_extensions.TypeAlias = typing.Literal[
    "BANNER_LINE", "PORTION_MARKING"
]
"""The display type of the classification banner. BANNER_LINE is the long classification string used in the header of a document; PORTION_MARKING is a short classification string used for individual paragraphs"""


class CreateGroupRequest(core.ModelBase):
    """CreateGroupRequest"""

    name: GroupName
    """The name of the Group."""

    organizations: typing.List[core_models.OrganizationRid]
    """The RIDs of the Organizations whose members can see this group. At least one Organization RID must be listed."""

    description: typing.Optional[str] = None
    """A description of the Group."""

    attributes: typing.Dict[AttributeName, AttributeValues]
    """A map of the Group's attributes. Attributes prefixed with "multipass:" are reserved for internal use by Foundry and are subject to change."""


class CreateMarkingCategoryRequest(core.ModelBase):
    """CreateMarkingCategoryRequest"""

    initial_permissions: MarkingCategoryPermissions = pydantic.Field(alias=str("initialPermissions"))  # type: ignore[literal-required]
    """
    The initial permissions for the Marking Category. This can be changed later through MarkingCategoryPermission operations.
    The provided permissions must include at least one ADMINISTER role assignment.

    WARNING: If you do not list your own principal ID or the ID of a Group that you are a member of as an
    ADMINISTER, you will create a Marking Category that you cannot administer.
    """

    name: MarkingCategoryName
    description: MarkingCategoryDescription


class CreateMarkingRequest(core.ModelBase):
    """CreateMarkingRequest"""

    initial_role_assignments: typing.List[MarkingRoleUpdate] = pydantic.Field(alias=str("initialRoleAssignments"))  # type: ignore[literal-required]
    """
    The initial roles that will be assigned when the Marking is created. At least one ADMINISTER role must be
    provided. This can be changed later through the MarkingRoleAssignment operations.

    WARNING: If you do not include your own principal ID or the ID of a Group that you are a member of,
    you will create a Marking that you cannot administer.
    """

    initial_members: typing.List[core_models.PrincipalId] = pydantic.Field(alias=str("initialMembers"))  # type: ignore[literal-required]
    """Users and Groups that will be able to view resources protected by this Marking. This can be changed later through the MarkingMember operations."""

    name: MarkingName
    description: typing.Optional[str] = None
    category_id: MarkingCategoryId = pydantic.Field(alias=str("categoryId"))  # type: ignore[literal-required]


class CreateOrganizationRequest(core.ModelBase):
    """CreateOrganizationRequest"""

    administrators: typing.List[core_models.PrincipalId]
    """The initial administrators of the Organization. At least one principal must be provided."""

    enrollment_rid: core_models.EnrollmentRid = pydantic.Field(alias=str("enrollmentRid"))  # type: ignore[literal-required]
    """The RID of the Enrollment that this Organization belongs to. This must be provided."""

    name: OrganizationName
    host: typing.Optional[HostName] = None
    """
    The primary host name of the Organization. This should be used when constructing URLs for users of this
    Organization.
    """

    description: typing.Optional[str] = None


class Enrollment(core.ModelBase):
    """Enrollment"""

    rid: core_models.EnrollmentRid
    name: EnrollmentName
    created_time: typing.Optional[core_models.CreatedTime] = pydantic.Field(alias=str("createdTime"), default=None)  # type: ignore[literal-required]


EnrollmentName: typing_extensions.TypeAlias = str
"""EnrollmentName"""


class EnrollmentRoleAssignment(core.ModelBase):
    """EnrollmentRoleAssignment"""

    principal_type: core_models.PrincipalType = pydantic.Field(alias=str("principalType"))  # type: ignore[literal-required]
    principal_id: core_models.PrincipalId = pydantic.Field(alias=str("principalId"))  # type: ignore[literal-required]
    role_id: core_models.RoleId = pydantic.Field(alias=str("roleId"))  # type: ignore[literal-required]


FlattenMarkingExpressionResult: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union["FlattenedMarkingExpression", "UnflattenableMarkingExpression"],
    pydantic.Field(discriminator="type"),
]
"""FlattenMarkingExpressionResult"""


class FlattenMarkingExpressionsRequest(core.ModelBase):
    """FlattenMarkingExpressionsRequest"""

    marking_expressions: typing.List[MarkingExpression] = pydantic.Field(alias=str("markingExpressions"))  # type: ignore[literal-required]
    """The expressions to flatten, in result order."""


class FlattenMarkingExpressionsResponse(core.ModelBase):
    """FlattenMarkingExpressionsResponse"""

    results: typing.List[FlattenMarkingExpressionResult]
    """A result for each input expression, in the same order."""


class FlattenedMarkingExpression(core.ModelBase):
    """FlattenedMarkingExpression"""

    marking_ids: typing.List[core_models.MarkingId] = pydantic.Field(alias=str("markingIds"))  # type: ignore[literal-required]
    """The flattened marking IDs. An empty list is a valid result with no marking IDs."""

    type: typing.Literal["flattened"] = "flattened"


class GetForResourcesRequest(core.ModelBase):
    """GetForResourcesRequest"""

    resource_rids: typing.List[core.RID] = pydantic.Field(alias=str("resourceRids"))  # type: ignore[literal-required]
    """Resource RIDs to include. The caller must have access to every resource."""

    display_type: typing.Optional[ClassificationBannerDisplayType] = pydantic.Field(alias=str("displayType"), default=None)  # type: ignore[literal-required]
    """The display type of the banner. Defaults to PORTION_MARKING. BANNER_LINE is the long classification string used in the header of a document; PORTION_MARKING is a short classification string used for individual paragraphs"""


class GetGroupsBatchRequestElement(core.ModelBase):
    """GetGroupsBatchRequestElement"""

    group_id: core_models.GroupId = pydantic.Field(alias=str("groupId"))  # type: ignore[literal-required]


class GetGroupsBatchResponse(core.ModelBase):
    """GetGroupsBatchResponse"""

    data: typing.Dict[core_models.GroupId, Group]


class GetMarkingsBatchRequestElement(core.ModelBase):
    """GetMarkingsBatchRequestElement"""

    marking_id: core_models.MarkingId = pydantic.Field(alias=str("markingId"))  # type: ignore[literal-required]


class GetMarkingsBatchResponse(core.ModelBase):
    """GetMarkingsBatchResponse"""

    data: typing.Dict[core_models.MarkingId, Marking]


class GetRolesBatchRequestElement(core.ModelBase):
    """GetRolesBatchRequestElement"""

    role_id: core_models.RoleId = pydantic.Field(alias=str("roleId"))  # type: ignore[literal-required]


class GetRolesBatchResponse(core.ModelBase):
    """GetRolesBatchResponse"""

    data: typing.Dict[core_models.RoleId, Role]


class GetUserMarkingsResponse(core.ModelBase):
    """GetUserMarkingsResponse"""

    view: typing.List[core_models.MarkingId]
    """
    The markings that the user has access to. The user will be able to access resources protected with these
    markings. This includes organization markings for organizations in which the user is a guest member.
    """


class GetUsersBatchRequestElement(core.ModelBase):
    """GetUsersBatchRequestElement"""

    user_id: core_models.UserId = pydantic.Field(alias=str("userId"))  # type: ignore[literal-required]
    status: typing.Optional[core_models.UserStatus] = None


class GetUsersBatchResponse(core.ModelBase):
    """GetUsersBatchResponse"""

    data: typing.Dict[core_models.UserId, User]


class Group(core.ModelBase):
    """Group"""

    id: core_models.GroupId
    name: GroupName
    """The name of the Group."""

    description: typing.Optional[str] = None
    """A description of the Group."""

    realm: core_models.Realm
    organizations: typing.List[core_models.OrganizationRid]
    """The RIDs of the Organizations whose members can see this group. At least one Organization RID must be listed."""

    attributes: typing.Dict[AttributeName, AttributeValues]
    """A map of the Group's attributes. Attributes prefixed with "multipass:" are reserved for internal use by Foundry and are subject to change."""


class GroupMember(core.ModelBase):
    """GroupMember"""

    principal_type: core_models.PrincipalType = pydantic.Field(alias=str("principalType"))  # type: ignore[literal-required]
    principal_id: core_models.PrincipalId = pydantic.Field(alias=str("principalId"))  # type: ignore[literal-required]
    expiration: typing.Optional[GroupMembershipExpiration] = None
    """
    The time at which this member's membership in the group will expire. This field will always be
    empty unless the `includeExpirations` query parameter is set to true in the list operation.
    """


class GroupMembership(core.ModelBase):
    """GroupMembership"""

    group_id: core_models.GroupId = pydantic.Field(alias=str("groupId"))  # type: ignore[literal-required]


GroupMembershipExpiration: typing_extensions.TypeAlias = core.AwareDatetime
"""GroupMembershipExpiration"""


class GroupMembershipExpirationPolicy(core.ModelBase):
    """GroupMembershipExpirationPolicy"""

    maximum_value: typing.Optional[GroupMembershipExpiration] = pydantic.Field(alias=str("maximumValue"), default=None)  # type: ignore[literal-required]
    """Members in this group must be added with expiration times that occur before this value."""

    maximum_duration: typing.Optional[core_models.DurationSeconds] = pydantic.Field(alias=str("maximumDuration"), default=None)  # type: ignore[literal-required]
    """Members in this group must be added with expirations that are less than this duration in seconds into the future from the time they are added."""


GroupName: typing_extensions.TypeAlias = str
"""The name of the Group."""


class GroupProviderInfo(core.ModelBase):
    """GroupProviderInfo"""

    provider_id: ProviderId = pydantic.Field(alias=str("providerId"))  # type: ignore[literal-required]
    """
    The ID of the Group in the external authentication provider. This value is determined by the authentication provider.
    At most one Group can have a given provider ID in a given Realm.
    """


class GroupSearchFilter(core.ModelBase):
    """GroupSearchFilter"""

    type: PrincipalFilterType
    value: str


class Host(core.ModelBase):
    """Host"""

    host_name: HostName = pydantic.Field(alias=str("hostName"))  # type: ignore[literal-required]


HostName: typing_extensions.TypeAlias = str
"""HostName"""


class ListAuthenticationProvidersResponse(core.ModelBase):
    """ListAuthenticationProvidersResponse"""

    data: typing.List[AuthenticationProvider]


class ListAvailableOrganizationRolesResponse(core.ModelBase):
    """ListAvailableOrganizationRolesResponse"""

    data: typing.List[core_models.Role]


class ListCurrentGroupsResponse(core.ModelBase):
    """ListCurrentGroupsResponse"""

    data: typing.List[Group]


class ListEnrollmentRoleAssignmentsResponse(core.ModelBase):
    """ListEnrollmentRoleAssignmentsResponse"""

    data: typing.List[EnrollmentRoleAssignment]


class ListGroupMembersResponse(core.ModelBase):
    """ListGroupMembersResponse"""

    data: typing.List[GroupMember]
    next_page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("nextPageToken"), default=None)  # type: ignore[literal-required]


class ListGroupMembershipsResponse(core.ModelBase):
    """ListGroupMembershipsResponse"""

    data: typing.List[GroupMembership]
    next_page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("nextPageToken"), default=None)  # type: ignore[literal-required]


class ListGroupsResponse(core.ModelBase):
    """ListGroupsResponse"""

    data: typing.List[Group]
    next_page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("nextPageToken"), default=None)  # type: ignore[literal-required]


class ListHostsResponse(core.ModelBase):
    """ListHostsResponse"""

    data: typing.List[Host]
    next_page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("nextPageToken"), default=None)  # type: ignore[literal-required]


class ListMarkingCategoriesResponse(core.ModelBase):
    """ListMarkingCategoriesResponse"""

    data: typing.List[MarkingCategory]
    next_page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("nextPageToken"), default=None)  # type: ignore[literal-required]


class ListMarkingMembersResponse(core.ModelBase):
    """ListMarkingMembersResponse"""

    data: typing.List[MarkingMember]
    next_page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("nextPageToken"), default=None)  # type: ignore[literal-required]


class ListMarkingRoleAssignmentsResponse(core.ModelBase):
    """ListMarkingRoleAssignmentsResponse"""

    data: typing.List[MarkingRoleAssignment]
    next_page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("nextPageToken"), default=None)  # type: ignore[literal-required]


class ListMarkingsResponse(core.ModelBase):
    """ListMarkingsResponse"""

    data: typing.List[Marking]
    next_page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("nextPageToken"), default=None)  # type: ignore[literal-required]


class ListOrganizationGuestMembersResponse(core.ModelBase):
    """ListOrganizationGuestMembersResponse"""

    data: typing.List[OrganizationGuestMember]


class ListOrganizationRoleAssignmentsResponse(core.ModelBase):
    """ListOrganizationRoleAssignmentsResponse"""

    data: typing.List[OrganizationRoleAssignment]


class ListUsersResponse(core.ModelBase):
    """ListUsersResponse"""

    data: typing.List[User]
    next_page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("nextPageToken"), default=None)  # type: ignore[literal-required]


class Marking(core.ModelBase):
    """Marking"""

    id: core_models.MarkingId
    category_id: MarkingCategoryId = pydantic.Field(alias=str("categoryId"))  # type: ignore[literal-required]
    name: MarkingName
    description: typing.Optional[str] = None
    organization: typing.Optional[core_models.OrganizationRid] = None
    """If this marking is associated with an Organization, its RID will be populated here."""

    priority: typing.Optional[core.Long] = None
    """The priority, only used on CBAC markings. Higher numbers mean higher priority."""

    prominence: typing.Optional[MarkingProminence] = None
    """A hint on whether to emphasize or deemphasize the marking. Only used on CBAC markings."""

    deleted: MarkingDeleted
    """Whether the Marking has been deleted."""

    created_time: core_models.CreatedTime = pydantic.Field(alias=str("createdTime"))  # type: ignore[literal-required]
    created_by: typing.Optional[core_models.CreatedBy] = pydantic.Field(alias=str("createdBy"), default=None)  # type: ignore[literal-required]


class MarkingCategory(core.ModelBase):
    """MarkingCategory"""

    id: MarkingCategoryId
    name: MarkingCategoryName
    description: MarkingCategoryDescription
    category_type: MarkingCategoryType = pydantic.Field(alias=str("categoryType"))  # type: ignore[literal-required]
    marking_type: MarkingType = pydantic.Field(alias=str("markingType"))  # type: ignore[literal-required]
    priority: typing.Optional[core.Long] = None
    """The priority, only used on CBAC categories. Higher numbers mean higher priority."""

    markings: typing.List[core_models.MarkingId]
    deleted: MarkingCategoryDeleted
    """Whether the Marking Category has been deleted."""

    created_time: core_models.CreatedTime = pydantic.Field(alias=str("createdTime"))  # type: ignore[literal-required]
    created_by: typing.Optional[core_models.CreatedBy] = pydantic.Field(alias=str("createdBy"), default=None)  # type: ignore[literal-required]


MarkingCategoryDeleted: typing_extensions.TypeAlias = bool
"""Whether the Marking Category has been deleted."""


MarkingCategoryDescription: typing_extensions.TypeAlias = str
"""MarkingCategoryDescription"""


MarkingCategoryId: typing_extensions.TypeAlias = str
"""
The ID of a marking category. For user-created categories, this will be a UUID. Markings associated with
Organizations are placed in a category with ID "Organization".
"""


MarkingCategoryName: typing_extensions.TypeAlias = str
"""MarkingCategoryName"""


class MarkingCategoryPermissions(core.ModelBase):
    """MarkingCategoryPermissions"""

    organization_rids: typing.List[core_models.OrganizationRid] = pydantic.Field(alias=str("organizationRids"))  # type: ignore[literal-required]
    """Users must be members of at least one of the Organizations in this list to view Markings in the category, regardless of their assigned roles."""

    roles: typing.List[MarkingCategoryRoleAssignment]
    is_public: MarkingCategoryPermissionsIsPublic = pydantic.Field(alias=str("isPublic"))  # type: ignore[literal-required]
    """If true, all users who are members of at least one of the Organizations from organizationRids can view the Markings in the category. If false, only users who are explicitly granted the VIEW role can view the Markings in the category."""


MarkingCategoryPermissionsIsPublic: typing_extensions.TypeAlias = bool
"""If true, all users who are members of at least one of the Organizations from organizationRids can view the Markings in the category. If false, only users who are explicitly granted the VIEW role can view the Markings in the category."""


MarkingCategoryRole: typing_extensions.TypeAlias = typing.Literal["ADMINISTER", "VIEW"]
"""
Represents the operations that a user can perform with regards to a Marking Category.
  * ADMINISTER: The user can update a Marking Category's metadata and permissions
  * VIEW: The user can view the Marking Category and the Markings within it.

NOTE: Permissions to administer or view a Marking Category do not confer any permissions to administer or view data protected by the Markings within that category.
"""


class MarkingCategoryRoleAssignment(core.ModelBase):
    """MarkingCategoryRoleAssignment"""

    role: MarkingCategoryRole
    principal_id: core_models.PrincipalId = pydantic.Field(alias=str("principalId"))  # type: ignore[literal-required]


MarkingCategoryType: typing_extensions.TypeAlias = typing.Literal["CONJUNCTIVE", "DISJUNCTIVE"]
"""MarkingCategoryType"""


class MarkingClause(core.ModelBase):
    """
    All markings in a clause must belong to the same category. A clause in a conjunctive category must contain
    exactly one marking.
    """

    or_: typing.List[core_models.MarkingId] = pydantic.Field(alias=str("or"))  # type: ignore[literal-required]
    """Any one of these markings satisfies the clause."""


MarkingDeleted: typing_extensions.TypeAlias = bool
"""Whether the Marking has been deleted."""


class MarkingExpression(core.ModelBase):
    """A marking expression in conjunctive normal form."""

    and_: typing.List[MarkingClause] = pydantic.Field(alias=str("and"))  # type: ignore[literal-required]
    """Every clause must be satisfied."""


class MarkingMember(core.ModelBase):
    """MarkingMember"""

    principal_type: core_models.PrincipalType = pydantic.Field(alias=str("principalType"))  # type: ignore[literal-required]
    principal_id: core_models.PrincipalId = pydantic.Field(alias=str("principalId"))  # type: ignore[literal-required]


MarkingName: typing_extensions.TypeAlias = str
"""MarkingName"""


MarkingProminence: typing_extensions.TypeAlias = typing.Literal["COMMON", "UNCOMMON"]
"""
How commonly a CBAC marking is used. COMMON markings are frequently applied; UNCOMMON
markings are rarely needed, so marking pickers may show them in a secondary list.
"""


MarkingRole: typing_extensions.TypeAlias = typing.Literal["ADMINISTER", "DECLASSIFY", "USE"]
"""
Represents the operations that a user can perform with regards to a Marking.
  * ADMINISTER: The user can add and remove members from the Marking, update Marking Role Assignments, and change Marking metadata.
  * DECLASSIFY: The user can remove the Marking from resources in the platform and stop the propagation of the Marking during a transform.
  * USE: The user can apply the marking to resources in the platform.
"""


class MarkingRoleAssignment(core.ModelBase):
    """MarkingRoleAssignment"""

    principal_type: core_models.PrincipalType = pydantic.Field(alias=str("principalType"))  # type: ignore[literal-required]
    principal_id: core_models.PrincipalId = pydantic.Field(alias=str("principalId"))  # type: ignore[literal-required]
    role: MarkingRole


MarkingRoleFilter: typing_extensions.TypeAlias = typing.Literal["DECLASSIFY", "USE"]
"""
A role to filter Markings by.
  * DECLASSIFY: The token can remove the Marking from resources in the platform and stop the propagation of the Marking during a transform.
  * USE: The token can apply the Marking to resources in the platform.
"""


class MarkingRoleUpdate(core.ModelBase):
    """MarkingRoleUpdate"""

    role: MarkingRole
    principal_id: core_models.PrincipalId = pydantic.Field(alias=str("principalId"))  # type: ignore[literal-required]


MarkingType: typing_extensions.TypeAlias = typing.Literal["MANDATORY", "CBAC"]
"""MarkingType"""


class OidcAuthenticationProtocol(core.ModelBase):
    """OidcAuthenticationProtocol"""

    type: typing.Literal["oidc"] = "oidc"


class Organization(core.ModelBase):
    """Organization"""

    rid: core_models.OrganizationRid
    name: OrganizationName
    description: typing.Optional[str] = None
    marking_id: core_models.MarkingId = pydantic.Field(alias=str("markingId"))  # type: ignore[literal-required]
    """
    The ID of this Organization's underlying marking. Organization guest access can be managed
    by updating the membership of this Marking.
    """

    host: typing.Optional[HostName] = None
    """
    The primary host name of the Organization. This should be used when constructing URLs for users of this
    Organization.
    """


class OrganizationGuestMember(core.ModelBase):
    """OrganizationGuestMember"""

    principal_type: core_models.PrincipalType = pydantic.Field(alias=str("principalType"))  # type: ignore[literal-required]
    principal_id: core_models.PrincipalId = pydantic.Field(alias=str("principalId"))  # type: ignore[literal-required]


OrganizationName: typing_extensions.TypeAlias = str
"""OrganizationName"""


class OrganizationRoleAssignment(core.ModelBase):
    """OrganizationRoleAssignment"""

    principal_type: core_models.PrincipalType = pydantic.Field(alias=str("principalType"))  # type: ignore[literal-required]
    principal_id: core_models.PrincipalId = pydantic.Field(alias=str("principalId"))  # type: ignore[literal-required]
    role_id: core_models.RoleId = pydantic.Field(alias=str("roleId"))  # type: ignore[literal-required]


class ParseClassificationsRequest(core.ModelBase):
    """ParseClassificationsRequest"""

    classification_strings: typing.List[str] = pydantic.Field(alias=str("classificationStrings"))  # type: ignore[literal-required]
    """
    The classification strings to parse, e.g. `MTS//MNF`. Requests must contain between 1 and 1000 entries.
    Duplicate entries count toward this limit but are parsed only once. An empty list returns a
    `MissingBatchRequest` error, and more than 1000 entries returns a `BatchRequestSizeExceededLimit` error.
    """


class ParseClassificationsResponse(core.ModelBase):
    """ParseClassificationsResponse"""

    parsed: typing.Dict[str, typing.List[core_models.MarkingId]]
    """Map of valid classification strings to their component marking IDs. Strings that could not be parsed are absent from this map and appear in 'errors' instead."""

    errors: typing.Dict[str, str]
    """Map of classification strings that could not be parsed to a human-readable error message."""


class PreregisterGroupRequest(core.ModelBase):
    """PreregisterGroupRequest"""

    name: GroupName
    organizations: typing.List[core_models.OrganizationRid]
    """The RIDs of the Organizations that can view this group."""


class PreregisterUserRequest(core.ModelBase):
    """PreregisterUserRequest"""

    username: UserUsername
    """The new user's username. This must match one of the provider's supported username patterns."""

    organization: core_models.OrganizationRid
    """
    The RID of the user's primary Organization. This may be changed when the user logs in for the first
    time depending on any configured Organization assignment rules.
    """

    given_name: typing.Optional[str] = pydantic.Field(alias=str("givenName"), default=None)  # type: ignore[literal-required]
    family_name: typing.Optional[str] = pydantic.Field(alias=str("familyName"), default=None)  # type: ignore[literal-required]
    email: typing.Optional[str] = None
    attributes: typing.Optional[typing.Dict[AttributeName, AttributeValues]] = None


PrincipalFilterType: typing_extensions.TypeAlias = typing.Literal["queryString"]
"""PrincipalFilterType"""


ProviderId: typing_extensions.TypeAlias = str
"""A value that uniquely identifies a User or Group in an external authentication provider. This value is determined by the external authentication provider and must be unique per Realm."""


class RemoveEnrollmentRoleAssignmentsRequest(core.ModelBase):
    """RemoveEnrollmentRoleAssignmentsRequest"""

    role_assignments: typing.List[core_models.RoleAssignmentUpdate] = pydantic.Field(alias=str("roleAssignments"))  # type: ignore[literal-required]


class RemoveGroupMembersRequest(core.ModelBase):
    """RemoveGroupMembersRequest"""

    principal_ids: typing.List[core_models.PrincipalId] = pydantic.Field(alias=str("principalIds"))  # type: ignore[literal-required]


class RemoveMarkingMembersRequest(core.ModelBase):
    """RemoveMarkingMembersRequest"""

    principal_ids: typing.List[core_models.PrincipalId] = pydantic.Field(alias=str("principalIds"))  # type: ignore[literal-required]


class RemoveMarkingRoleAssignmentsRequest(core.ModelBase):
    """RemoveMarkingRoleAssignmentsRequest"""

    role_assignments: typing.List[MarkingRoleUpdate] = pydantic.Field(alias=str("roleAssignments"))  # type: ignore[literal-required]


class RemoveOrganizationGuestMembersRequest(core.ModelBase):
    """RemoveOrganizationGuestMembersRequest"""

    principal_ids: typing.List[core_models.PrincipalId] = pydantic.Field(alias=str("principalIds"))  # type: ignore[literal-required]


class RemoveOrganizationRoleAssignmentsRequest(core.ModelBase):
    """RemoveOrganizationRoleAssignmentsRequest"""

    role_assignments: typing.List[core_models.RoleAssignmentUpdate] = pydantic.Field(alias=str("roleAssignments"))  # type: ignore[literal-required]


class ReplaceGroupMembershipExpirationPolicyRequest(core.ModelBase):
    """ReplaceGroupMembershipExpirationPolicyRequest"""

    maximum_duration: typing.Optional[core_models.DurationSeconds] = pydantic.Field(alias=str("maximumDuration"), default=None)  # type: ignore[literal-required]
    """Members in this group must be added with expirations that are less than this duration in seconds into the future from the time they are added."""

    maximum_value: typing.Optional[GroupMembershipExpiration] = pydantic.Field(alias=str("maximumValue"), default=None)  # type: ignore[literal-required]
    """Members in this group must be added with expiration times that occur before this value."""


class ReplaceGroupProviderInfoRequest(core.ModelBase):
    """ReplaceGroupProviderInfoRequest"""

    provider_id: ProviderId = pydantic.Field(alias=str("providerId"))  # type: ignore[literal-required]
    """
    The ID of the Group in the external authentication provider. This value is determined by the authentication provider.
    At most one Group can have a given provider ID in a given Realm.
    """


class ReplaceGroupRequest(core.ModelBase):
    """ReplaceGroupRequest"""

    name: GroupName
    """The name of the Group."""

    organizations: typing.List[core_models.OrganizationRid]
    """The RIDs of the Organizations whose members can see this group. At least one Organization RID must be listed."""

    description: typing.Optional[str] = None
    """A description of the Group."""

    attributes: typing.Dict[AttributeName, AttributeValues]
    """A map of the Group's attributes. Attributes prefixed with "multipass:" are reserved for internal use by Foundry and are subject to change."""


class ReplaceMarkingCategoryRequest(core.ModelBase):
    """ReplaceMarkingCategoryRequest"""

    name: MarkingCategoryName
    description: MarkingCategoryDescription


class ReplaceMarkingRequest(core.ModelBase):
    """ReplaceMarkingRequest"""

    name: MarkingName
    description: typing.Optional[str] = None


class ReplaceOrganizationRequest(core.ModelBase):
    """ReplaceOrganizationRequest"""

    name: OrganizationName
    host: typing.Optional[HostName] = None
    """
    The primary host name of the Organization. This should be used when constructing URLs for users of this
    Organization.
    """

    description: typing.Optional[str] = None


class ReplaceUserProviderInfoRequest(core.ModelBase):
    """ReplaceUserProviderInfoRequest"""

    provider_id: ProviderId = pydantic.Field(alias=str("providerId"))  # type: ignore[literal-required]
    """
    The ID of the User in the external authentication provider. This value is determined by the authentication provider.
    At most one User can have a given provider ID in a given Realm.
    """


class Role(core.ModelBase):
    """Role"""

    id: core_models.RoleId
    display_name: RoleDisplayName = pydantic.Field(alias=str("displayName"))  # type: ignore[literal-required]
    description: RoleDescription
    operations: typing.List[str]
    """A list of permissions that this role has."""

    can_assigns: typing.List[core_models.RoleId] = pydantic.Field(alias=str("canAssigns"))  # type: ignore[literal-required]
    """A list of roles that this role inherits."""


RoleDescription: typing_extensions.TypeAlias = str
"""RoleDescription"""


RoleDisplayName: typing_extensions.TypeAlias = str
"""RoleDisplayName"""


class SamlAuthenticationProtocol(core.ModelBase):
    """SamlAuthenticationProtocol"""

    service_provider_metadata: SamlServiceProviderMetadata = pydantic.Field(alias=str("serviceProviderMetadata"))  # type: ignore[literal-required]
    type: typing.Literal["saml"] = "saml"


class SamlServiceProviderMetadata(core.ModelBase):
    """Information that describes a Foundry Authentication Provider as a SAML service provider. All information listed here is generated by Foundry."""

    entity_id: str = pydantic.Field(alias=str("entityId"))  # type: ignore[literal-required]
    """The static SAML entity ID that represents this service provider."""

    metadata_url: str = pydantic.Field(alias=str("metadataUrl"))  # type: ignore[literal-required]
    """A public URL from which this service provider metadata can be downloaded as XML."""

    acs_urls: typing.List[str] = pydantic.Field(alias=str("acsUrls"))  # type: ignore[literal-required]
    """
    The Assertion Consumer Service (ACS) URLs for this service provider, to which the SAML identity provider
    redirects authentication responses.
    """

    logout_urls: typing.List[str] = pydantic.Field(alias=str("logoutUrls"))  # type: ignore[literal-required]
    """The URLs for this service provider to which the SAML identity provider sends logout requests."""

    certificates: typing.List[CertificateInfo]


class SearchGroupsRequest(core.ModelBase):
    """SearchGroupsRequest"""

    where: GroupSearchFilter
    page_size: typing.Optional[core_models.PageSize] = pydantic.Field(alias=str("pageSize"), default=None)  # type: ignore[literal-required]
    page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("pageToken"), default=None)  # type: ignore[literal-required]


class SearchGroupsResponse(core.ModelBase):
    """SearchGroupsResponse"""

    data: typing.List[Group]
    next_page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("nextPageToken"), default=None)  # type: ignore[literal-required]


class SearchUsersRequest(core.ModelBase):
    """SearchUsersRequest"""

    where: UserSearchFilter
    page_size: typing.Optional[core_models.PageSize] = pydantic.Field(alias=str("pageSize"), default=None)  # type: ignore[literal-required]
    page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("pageToken"), default=None)  # type: ignore[literal-required]


class SearchUsersResponse(core.ModelBase):
    """SearchUsersResponse"""

    data: typing.List[User]
    next_page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("nextPageToken"), default=None)  # type: ignore[literal-required]


class UnflattenableMarkingExpression(core.ModelBase):
    """No flat set of markings could be produced for the expression."""

    type: typing.Literal["unflattenable"] = "unflattenable"


class User(core.ModelBase):
    """User"""

    id: core_models.UserId
    username: UserUsername
    """The Foundry username of the User. This is unique within the realm."""

    given_name: typing.Optional[str] = pydantic.Field(alias=str("givenName"), default=None)  # type: ignore[literal-required]
    """The given name of the User."""

    family_name: typing.Optional[str] = pydantic.Field(alias=str("familyName"), default=None)  # type: ignore[literal-required]
    """The family name (last name) of the User."""

    email: typing.Optional[str] = None
    """The email at which to contact a User. Multiple users may have the same email address."""

    realm: core_models.Realm
    organization: typing.Optional[core_models.OrganizationRid] = None
    """The RID of the user's primary Organization. This will be blank for third-party application service users."""

    status: core_models.UserStatus
    """The current status of the user."""

    attributes: typing.Dict[AttributeName, AttributeValues]
    """
    A map of the User's attributes. Attributes prefixed with "multipass:" are reserved for internal use by
    Foundry and are subject to change. Additional attributes may be configured by Foundry administrators in 
    Control Panel and populated by the User's SSO provider upon login.
    """


class UserProviderInfo(core.ModelBase):
    """UserProviderInfo"""

    provider_id: ProviderId = pydantic.Field(alias=str("providerId"))  # type: ignore[literal-required]
    """
    The ID of the User in the external authentication provider. This value is determined by the authentication provider.
    At most one User can have a given provider ID in a given Realm.
    """


class UserSearchFilter(core.ModelBase):
    """UserSearchFilter"""

    type: PrincipalFilterType
    value: str


UserUsername: typing_extensions.TypeAlias = str
"""The Foundry username of the User. This is unique within the realm."""


core.resolve_forward_references_in_module(__name__)

__all__ = [
    "AddEnrollmentRoleAssignmentsRequest",
    "AddGroupMembersRequest",
    "AddMarkingMembersRequest",
    "AddMarkingRoleAssignmentsRequest",
    "AddOrganizationGuestMembersRequest",
    "AddOrganizationRoleAssignmentsRequest",
    "AttributeName",
    "AttributeValue",
    "AttributeValues",
    "AuthenticationProtocol",
    "AuthenticationProvider",
    "AuthenticationProviderEnabled",
    "AuthenticationProviderName",
    "AuthenticationProviderRid",
    "CanonicalizeMarkingsRequest",
    "CanonicalizeMarkingsResponse",
    "CbacBanner",
    "CbacBannerClassificationString",
    "CbacMarkingRestrictions",
    "CbacMarkingRestrictionsIsValid",
    "CbacMarkingRestrictionsUserSatisfiesMarkings",
    "CertificateInfo",
    "CertificateUsageType",
    "ClassificationBannerDisplayType",
    "CreateGroupRequest",
    "CreateMarkingCategoryRequest",
    "CreateMarkingRequest",
    "CreateOrganizationRequest",
    "Enrollment",
    "EnrollmentName",
    "EnrollmentRoleAssignment",
    "FlattenMarkingExpressionResult",
    "FlattenMarkingExpressionsRequest",
    "FlattenMarkingExpressionsResponse",
    "FlattenedMarkingExpression",
    "GetForResourcesRequest",
    "GetGroupsBatchRequestElement",
    "GetGroupsBatchResponse",
    "GetMarkingsBatchRequestElement",
    "GetMarkingsBatchResponse",
    "GetRolesBatchRequestElement",
    "GetRolesBatchResponse",
    "GetUserMarkingsResponse",
    "GetUsersBatchRequestElement",
    "GetUsersBatchResponse",
    "Group",
    "GroupMember",
    "GroupMembership",
    "GroupMembershipExpiration",
    "GroupMembershipExpirationPolicy",
    "GroupName",
    "GroupProviderInfo",
    "GroupSearchFilter",
    "Host",
    "HostName",
    "ListAuthenticationProvidersResponse",
    "ListAvailableOrganizationRolesResponse",
    "ListCurrentGroupsResponse",
    "ListEnrollmentRoleAssignmentsResponse",
    "ListGroupMembersResponse",
    "ListGroupMembershipsResponse",
    "ListGroupsResponse",
    "ListHostsResponse",
    "ListMarkingCategoriesResponse",
    "ListMarkingMembersResponse",
    "ListMarkingRoleAssignmentsResponse",
    "ListMarkingsResponse",
    "ListOrganizationGuestMembersResponse",
    "ListOrganizationRoleAssignmentsResponse",
    "ListUsersResponse",
    "Marking",
    "MarkingCategory",
    "MarkingCategoryDeleted",
    "MarkingCategoryDescription",
    "MarkingCategoryId",
    "MarkingCategoryName",
    "MarkingCategoryPermissions",
    "MarkingCategoryPermissionsIsPublic",
    "MarkingCategoryRole",
    "MarkingCategoryRoleAssignment",
    "MarkingCategoryType",
    "MarkingClause",
    "MarkingDeleted",
    "MarkingExpression",
    "MarkingMember",
    "MarkingName",
    "MarkingProminence",
    "MarkingRole",
    "MarkingRoleAssignment",
    "MarkingRoleFilter",
    "MarkingRoleUpdate",
    "MarkingType",
    "OidcAuthenticationProtocol",
    "Organization",
    "OrganizationGuestMember",
    "OrganizationName",
    "OrganizationRoleAssignment",
    "ParseClassificationsRequest",
    "ParseClassificationsResponse",
    "PreregisterGroupRequest",
    "PreregisterUserRequest",
    "PrincipalFilterType",
    "ProviderId",
    "RemoveEnrollmentRoleAssignmentsRequest",
    "RemoveGroupMembersRequest",
    "RemoveMarkingMembersRequest",
    "RemoveMarkingRoleAssignmentsRequest",
    "RemoveOrganizationGuestMembersRequest",
    "RemoveOrganizationRoleAssignmentsRequest",
    "ReplaceGroupMembershipExpirationPolicyRequest",
    "ReplaceGroupProviderInfoRequest",
    "ReplaceGroupRequest",
    "ReplaceMarkingCategoryRequest",
    "ReplaceMarkingRequest",
    "ReplaceOrganizationRequest",
    "ReplaceUserProviderInfoRequest",
    "Role",
    "RoleDescription",
    "RoleDisplayName",
    "SamlAuthenticationProtocol",
    "SamlServiceProviderMetadata",
    "SearchGroupsRequest",
    "SearchGroupsResponse",
    "SearchUsersRequest",
    "SearchUsersResponse",
    "UnflattenableMarkingExpression",
    "User",
    "UserProviderInfo",
    "UserSearchFilter",
    "UserUsername",
]
