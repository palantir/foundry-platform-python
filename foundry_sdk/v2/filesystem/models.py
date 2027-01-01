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


class AccessRequirements(core.ModelBase):
    """
    Access requirements for a resource are composed of Markings and Organizations. Organizations are disjunctive,
    while Markings are conjunctive.
    """

    organizations: typing.List[Organization]
    markings: typing.List[Marking]


class AddExternalResourceReferenceRequest(core.ModelBase):
    """A request to add an external resource as a reference to a project"""

    resource_rid: core.RID = pydantic.Field(alias=str("resourceRid"))  # type: ignore[literal-required]
    """The resource identifier of the external resource to add as a reference. Note that this is not a Foundry filesystem resource."""

    import_name: str = pydantic.Field(alias=str("importName"))  # type: ignore[literal-required]
    """A user-provided label for this reference, used to identify the import within the project."""

    type: typing.Literal["external"] = "external"


class AddFilesystemResourceReferenceRequest(core.ModelBase):
    """A request to add a resource from the filesystem as a reference to a project"""

    resource_rid: ResourceRid = pydantic.Field(alias=str("resourceRid"))  # type: ignore[literal-required]
    type: typing.Literal["filesystem"] = "filesystem"


class AddMarkingsRequest(core.ModelBase):
    """AddMarkingsRequest"""

    marking_ids: typing.List[core_models.MarkingId] = pydantic.Field(alias=str("markingIds"))  # type: ignore[literal-required]


class AddOrganizationsRequest(core.ModelBase):
    """AddOrganizationsRequest"""

    organization_rids: typing.List[core_models.OrganizationRid] = pydantic.Field(alias=str("organizationRids"))  # type: ignore[literal-required]


class AddProjectResourceReferencesRequest(core.ModelBase):
    """AddProjectResourceReferencesRequest"""

    resources: typing.List[AddResourceReferenceRequest]


AddResourceReferenceRequest: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union["AddExternalResourceReferenceRequest", "AddFilesystemResourceReferenceRequest"],
    pydantic.Field(discriminator="type"),
]
"""A request to add a resource as a reference to a project"""


class AddResourceRolesRequest(core.ModelBase):
    """AddResourceRolesRequest"""

    roles: typing.List[ResourceRoleIdentifier]


class AddResourceTagsRequest(core.ModelBase):
    """AddResourceTagsRequest"""

    tag_rids: typing.List[TagRid] = pydantic.Field(alias=str("tagRids"))  # type: ignore[literal-required]


class CreateFolderRequest(core.ModelBase):
    """CreateFolderRequest"""

    parent_folder_rid: FolderRid = pydantic.Field(alias=str("parentFolderRid"))  # type: ignore[literal-required]
    """
    The parent folder Resource Identifier (RID). For Projects, this will be the Space RID and for Spaces,
    this value will be the root folder (`ri.compass.main.folder.0`).
    """

    display_name: ResourceDisplayName = pydantic.Field(alias=str("displayName"))  # type: ignore[literal-required]


class CreateProjectFromTemplateRequest(core.ModelBase):
    """CreateProjectFromTemplateRequest"""

    template_rid: ProjectTemplateRid = pydantic.Field(alias=str("templateRid"))  # type: ignore[literal-required]
    variable_values: typing.Dict[ProjectTemplateVariableId, ProjectTemplateVariableValue] = pydantic.Field(alias=str("variableValues"))  # type: ignore[literal-required]
    default_roles: typing.Optional[typing.List[core_models.RoleId]] = pydantic.Field(alias=str("defaultRoles"), default=None)  # type: ignore[literal-required]
    organization_rids: typing.Optional[typing.List[core_models.OrganizationRid]] = pydantic.Field(alias=str("organizationRids"), default=None)  # type: ignore[literal-required]
    project_description: typing.Optional[str] = pydantic.Field(alias=str("projectDescription"), default=None)  # type: ignore[literal-required]


class CreateProjectRequest(core.ModelBase):
    """CreateProjectRequest"""

    display_name: ResourceDisplayName = pydantic.Field(alias=str("displayName"))  # type: ignore[literal-required]
    description: typing.Optional[str] = None
    space_rid: SpaceRid = pydantic.Field(alias=str("spaceRid"))  # type: ignore[literal-required]
    role_grants: typing.Dict[core_models.RoleId, typing.List[PrincipalWithId]] = pydantic.Field(alias=str("roleGrants"))  # type: ignore[literal-required]
    default_roles: typing.List[core_models.RoleId] = pydantic.Field(alias=str("defaultRoles"))  # type: ignore[literal-required]
    organization_rids: typing.List[core_models.OrganizationRid] = pydantic.Field(alias=str("organizationRids"))  # type: ignore[literal-required]
    resource_level_role_grants_allowed: typing.Optional[bool] = pydantic.Field(alias=str("resourceLevelRoleGrantsAllowed"), default=None)  # type: ignore[literal-required]
    """
    Whether role grants should be allowed on individual resources within the Project.
    When not specified, defaults to true.
    """


class CreateSpaceRequest(core.ModelBase):
    """CreateSpaceRequest"""

    enrollment_rid: core_models.EnrollmentRid = pydantic.Field(alias=str("enrollmentRid"))  # type: ignore[literal-required]
    """The RID of the Enrollment that this Space belongs to."""

    usage_account_rid: typing.Optional[UsageAccountRid] = pydantic.Field(alias=str("usageAccountRid"), default=None)  # type: ignore[literal-required]
    """The RID of the Usage Account for this Space. Resource usage for projects in this space will accrue to this Usage Account by default. If not provided, the default Usage Account for this Enrollment will be used."""

    file_system_id: typing.Optional[FileSystemId] = pydantic.Field(alias=str("fileSystemId"), default=None)  # type: ignore[literal-required]
    """The ID of the Filesystem for this Space, which is where the contents of the Space are stored. If not provided, the default Filesystem for this Enrollment will be used."""

    display_name: ResourceDisplayName = pydantic.Field(alias=str("displayName"))  # type: ignore[literal-required]
    organizations: typing.List[core_models.OrganizationRid]
    """The list of Organizations that are provisioned access to this Space. In order to access this Space, a user must be a member of at least one of these Organizations."""

    description: typing.Optional[str] = None
    """The description of the Space."""

    deletion_policy_organizations: typing.List[core_models.OrganizationRid] = pydantic.Field(alias=str("deletionPolicyOrganizations"))  # type: ignore[literal-required]
    """By default, this Space will use a Last Out deletion policy, meaning that this Space and its projects will be deleted when the last Organization listed here is deleted. Only Organizations in the Space's Enrollment can be included here."""

    default_role_set_id: typing.Optional[core_models.RoleSetId] = pydantic.Field(alias=str("defaultRoleSetId"), default=None)  # type: ignore[literal-required]
    """The ID of the default Role Set for this Space, which defines the set of roles that Projects in this Space must use. If not provided, the default Role Set for Projects will be used."""

    resource_queue_rid: typing.Optional[ResourceQueueRid] = pydantic.Field(alias=str("resourceQueueRid"), default=None)  # type: ignore[literal-required]
    """The RID of the default Resource Queue for new Projects in this Space. If omitted when creating a Space, Project creation can fail on enrollments with resource queues enabled. If omitted when replacing a Space, the existing queue is preserved."""


class Everyone(core.ModelBase):
    """A principal representing all users of the platform."""

    type: typing.Literal["everyone"] = "everyone"


FileSystemId: typing_extensions.TypeAlias = str
"""The ID of the filesystem that will be used for all projects in the Space."""


class Folder(core.ModelBase):
    """Folder"""

    rid: FolderRid
    display_name: ResourceDisplayName = pydantic.Field(alias=str("displayName"))  # type: ignore[literal-required]
    description: typing.Optional[str] = None
    """The description associated with the Folder."""

    documentation: typing.Optional[str] = None
    """The documentation associated with the Folder."""

    path: ResourcePath
    type: FolderType
    created_by: core_models.CreatedBy = pydantic.Field(alias=str("createdBy"))  # type: ignore[literal-required]
    updated_by: core_models.UpdatedBy = pydantic.Field(alias=str("updatedBy"))  # type: ignore[literal-required]
    created_time: core_models.CreatedTime = pydantic.Field(alias=str("createdTime"))  # type: ignore[literal-required]
    updated_time: core_models.UpdatedTime = pydantic.Field(alias=str("updatedTime"))  # type: ignore[literal-required]
    trash_status: TrashStatus = pydantic.Field(alias=str("trashStatus"))  # type: ignore[literal-required]
    """
    The trash status of the Folder. If trashed, this could either be because the Folder itself has been
    trashed or because one of its ancestors has been trashed.
    """

    parent_folder_rid: FolderRid = pydantic.Field(alias=str("parentFolderRid"))  # type: ignore[literal-required]
    """
    The parent folder Resource Identifier (RID). For Projects, this will be the Space RID and for Spaces,
    this value will be the root folder (`ri.compass.main.folder.0`).
    """

    project_rid: typing.Optional[ProjectRid] = pydantic.Field(alias=str("projectRid"), default=None)  # type: ignore[literal-required]
    """
    The Project Resource Identifier (RID) that the Folder lives in. If the Folder is a Space, this value will
    not be defined.
    """

    space_rid: SpaceRid = pydantic.Field(alias=str("spaceRid"))  # type: ignore[literal-required]
    """
    The Space Resource Identifier (RID) that the Folder lives in. If the Folder is a Space, this value will
    be the same as the Folder RID.
    """


FolderRid: typing_extensions.TypeAlias = core.RID
"""The unique resource identifier (RID) of a Folder."""


FolderType: typing_extensions.TypeAlias = typing.Literal["FOLDER", "SPACE", "PROJECT"]
"""
A folder can be a regular Folder, a
[Project](https://palantir.com/docs/foundry/getting-started/projects-and-resources/#projects) or a
[Space](https://palantir.com/docs/foundry/security/orgs-and-spaces/#spaces).
"""


class GetByPathResourcesBatchRequestElement(core.ModelBase):
    """GetByPathResourcesBatchRequestElement"""

    path: ResourcePath
    """The path to the resource. The leading slash is optional."""


class GetByPathResourcesBatchResponse(core.ModelBase):
    """GetByPathResourcesBatchResponse"""

    data: typing.List[Resource]


class GetFoldersBatchRequestElement(core.ModelBase):
    """GetFoldersBatchRequestElement"""

    folder_rid: FolderRid = pydantic.Field(alias=str("folderRid"))  # type: ignore[literal-required]


class GetFoldersBatchResponse(core.ModelBase):
    """GetFoldersBatchResponse"""

    data: typing.Dict[FolderRid, Folder]


class GetRecentlyViewedResponse(core.ModelBase):
    """Response containing the resources most recently viewed by the calling user."""

    data: typing.List[RecentlyViewedResource]
    """The list of recently viewed resources, ordered from most to least recently viewed."""


class GetResourcesBatchRequestElement(core.ModelBase):
    """GetResourcesBatchRequestElement"""

    resource_rid: ResourceRid = pydantic.Field(alias=str("resourceRid"))  # type: ignore[literal-required]


class GetResourcesBatchResponse(core.ModelBase):
    """GetResourcesBatchResponse"""

    data: typing.Dict[ResourceRid, Resource]


IsDirectlyApplied: typing_extensions.TypeAlias = bool
"""
Boolean flag to indicate if the marking is directly applied to the resource, or if it's applied
to a parent resource and inherited by the current resource.
"""


class ListChildrenOfFolderResponse(core.ModelBase):
    """ListChildrenOfFolderResponse"""

    data: typing.List[Resource]
    next_page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("nextPageToken"), default=None)  # type: ignore[literal-required]


class ListMarkingsOfResourceResponse(core.ModelBase):
    """ListMarkingsOfResourceResponse"""

    data: typing.List[core_models.MarkingId]
    next_page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("nextPageToken"), default=None)  # type: ignore[literal-required]


class ListOrganizationsOfProjectResponse(core.ModelBase):
    """ListOrganizationsOfProjectResponse"""

    data: typing.List[core_models.OrganizationRid]
    next_page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("nextPageToken"), default=None)  # type: ignore[literal-required]


class ListProjectResourceReferencesResponse(core.ModelBase):
    """ListProjectResourceReferencesResponse"""

    data: typing.List[ProjectResourceReference]
    next_page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("nextPageToken"), default=None)  # type: ignore[literal-required]


class ListResourceRolesResponse(core.ModelBase):
    """ListResourceRolesResponse"""

    data: typing.List[ResourceRole]
    next_page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("nextPageToken"), default=None)  # type: ignore[literal-required]


class ListResourceTagsResponse(core.ModelBase):
    """ListResourceTagsResponse"""

    data: typing.List[ResourceTag]


class ListSpacesResponse(core.ModelBase):
    """ListSpacesResponse"""

    data: typing.List[Space]
    next_page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("nextPageToken"), default=None)  # type: ignore[literal-required]


class Marking(core.ModelBase):
    """
    [Markings](https://palantir.com/docs/foundry/security/markings/) provide an additional level of access control for files,
    folders, and Projects within Foundry. Markings define eligibility criteria that restrict visibility
    and actions to users who meet those criteria. To access a resource, a user must be a member of all
    Markings applied to a resource to access it.
    """

    marking_id: core_models.MarkingId = pydantic.Field(alias=str("markingId"))  # type: ignore[literal-required]
    is_directly_applied: IsDirectlyApplied = pydantic.Field(alias=str("isDirectlyApplied"))  # type: ignore[literal-required]


class Organization(core.ModelBase):
    """
    [Organizations](https://palantir.com/docs/foundry/security/orgs-and-spaces/#organizations) are access requirements applied to
    Projects that enforce strict silos between groups of users and resources. Every user is a member of only
    one Organization, but can be a guest member of multiple Organizations. In order to meet access requirements,
    users must be a member or guest member of at least one Organization applied to a Project.
    Organizations are inherited via the file hierarchy and direct dependencies.
    """

    marking_id: core_models.MarkingId = pydantic.Field(alias=str("markingId"))  # type: ignore[literal-required]
    organization_rid: core_models.OrganizationRid = pydantic.Field(alias=str("organizationRid"))  # type: ignore[literal-required]
    is_directly_applied: IsDirectlyApplied = pydantic.Field(alias=str("isDirectlyApplied"))  # type: ignore[literal-required]


class PrincipalIdOnly(core.ModelBase):
    """Represents a principal with just an ID, without the type."""

    principal_id: core_models.PrincipalId = pydantic.Field(alias=str("principalId"))  # type: ignore[literal-required]
    type: typing.Literal["principalIdOnly"] = "principalIdOnly"


class PrincipalWithId(core.ModelBase):
    """Represents a user principal or group principal with an ID."""

    principal_id: core_models.PrincipalId = pydantic.Field(alias=str("principalId"))  # type: ignore[literal-required]
    principal_type: core_models.PrincipalType = pydantic.Field(alias=str("principalType"))  # type: ignore[literal-required]
    type: typing.Literal["principalWithId"] = "principalWithId"


class Project(core.ModelBase):
    """Project"""

    rid: ProjectRid
    display_name: ResourceDisplayName = pydantic.Field(alias=str("displayName"))  # type: ignore[literal-required]
    """The display name of the Project. Must be unique and cannot contain a /"""

    description: typing.Optional[str] = None
    """The description associated with the Project."""

    documentation: typing.Optional[str] = None
    """The documentation associated with the Project."""

    path: ResourcePath
    created_by: core_models.CreatedBy = pydantic.Field(alias=str("createdBy"))  # type: ignore[literal-required]
    updated_by: core_models.UpdatedBy = pydantic.Field(alias=str("updatedBy"))  # type: ignore[literal-required]
    created_time: core_models.CreatedTime = pydantic.Field(alias=str("createdTime"))  # type: ignore[literal-required]
    updated_time: core_models.UpdatedTime = pydantic.Field(alias=str("updatedTime"))  # type: ignore[literal-required]
    trash_status: TrashStatus = pydantic.Field(alias=str("trashStatus"))  # type: ignore[literal-required]
    """The trash status of the Project."""

    space_rid: SpaceRid = pydantic.Field(alias=str("spaceRid"))  # type: ignore[literal-required]
    """The Space Resource Identifier (RID) that the Project lives in."""

    resource_level_role_grants_allowed: ProjectResourceLevelRoleGrantsAllowed = pydantic.Field(alias=str("resourceLevelRoleGrantsAllowed"))  # type: ignore[literal-required]
    """Whether role grants are allowed on individual resources within the Project."""


class ProjectExternalResourceReference(core.ModelBase):
    """A reference to a resource that exists outside of the Foundry filesystem such as a spark profile or an LLM model."""

    resource_rid: core.RID = pydantic.Field(alias=str("resourceRid"))  # type: ignore[literal-required]
    """The resource identifier of the external resource."""

    name: str
    """The user-provided label for this reference, used to identify the import within the project."""

    imported_at: core.AwareDatetime = pydantic.Field(alias=str("importedAt"))  # type: ignore[literal-required]
    imported_by: core_models.UserId = pydantic.Field(alias=str("importedBy"))  # type: ignore[literal-required]
    type: typing.Literal["external"] = "external"


class ProjectFilesystemResourceReference(core.ModelBase):
    """A reference to a resource that exists within another project"""

    resource_rid: ResourceRid = pydantic.Field(alias=str("resourceRid"))  # type: ignore[literal-required]
    name: str
    """The display name of the referenced resource."""

    imported_at: core.AwareDatetime = pydantic.Field(alias=str("importedAt"))  # type: ignore[literal-required]
    imported_by: core_models.UserId = pydantic.Field(alias=str("importedBy"))  # type: ignore[literal-required]
    type: typing.Literal["filesystem"] = "filesystem"


ProjectResourceLevelRoleGrantsAllowed: typing_extensions.TypeAlias = bool
"""Whether role grants are allowed on individual resources within the Project."""


class ProjectResourceReference(core.ModelBase):
    """ProjectResourceReference"""

    reference: ProjectResourceReferenceUnion


ProjectResourceReferenceType: typing_extensions.TypeAlias = typing.Literal["EXTERNAL", "FILESYSTEM"]
"""
A type of resource that has been referenced. A FILESYSTEM resource is anything that you can find in a Foundry
file tree within a project. An EXTERNAL resource exists outside of the Foundry filesystem, such as a spark
profile or an LLM model.
"""


ProjectResourceReferenceUnion: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union["ProjectExternalResourceReference", "ProjectFilesystemResourceReference"],
    pydantic.Field(discriminator="type"),
]
"""
A [reference](https://palantir.com/docs/foundry/security/projects-and-roles/#references) represents a resource from outside of 
the current project that has been imported to the given project.
"""


ProjectRid: typing_extensions.TypeAlias = core.RID
"""The unique resource identifier (RID) of a Project."""


ProjectTemplateRid: typing_extensions.TypeAlias = core.RID
"""The unique resource identifier (RID) of a project template."""


ProjectTemplateVariableId: typing_extensions.TypeAlias = str
"""An identifier for a variable used in a project template."""


ProjectTemplateVariableValue: typing_extensions.TypeAlias = str
"""The value assigned to a variable used in a project template."""


RecentlyViewedLimit: typing_extensions.TypeAlias = int
"""
The maximum number of recently viewed resources to return.

Validation rules:
 * must be greater than or equal to 1
"""


class RecentlyViewedResource(core.ModelBase):
    """A resource that was recently viewed by the calling user, along with when it was last viewed."""

    resource: Resource
    last_viewed: core.AwareDatetime = pydantic.Field(alias=str("lastViewed"))  # type: ignore[literal-required]
    """The timestamp at which the calling user last viewed this resource."""


class RemoveMarkingsRequest(core.ModelBase):
    """RemoveMarkingsRequest"""

    marking_ids: typing.List[core_models.MarkingId] = pydantic.Field(alias=str("markingIds"))  # type: ignore[literal-required]


class RemoveOrganizationsRequest(core.ModelBase):
    """RemoveOrganizationsRequest"""

    organization_rids: typing.List[core_models.OrganizationRid] = pydantic.Field(alias=str("organizationRids"))  # type: ignore[literal-required]


class RemoveProjectResourceReferencesRequest(core.ModelBase):
    """RemoveProjectResourceReferencesRequest"""

    resources: typing.List[core.RID]
    """The resource identifiers to remove as references. These may be either filesystem or external resource identifiers."""


class RemoveResourceRolesRequest(core.ModelBase):
    """RemoveResourceRolesRequest"""

    roles: typing.List[ResourceRoleIdentifier]


class RemoveResourceTagsRequest(core.ModelBase):
    """RemoveResourceTagsRequest"""

    tag_rids: typing.List[TagRid] = pydantic.Field(alias=str("tagRids"))  # type: ignore[literal-required]


class ReplaceFolderRequest(core.ModelBase):
    """ReplaceFolderRequest"""

    parent_folder_rid: FolderRid = pydantic.Field(alias=str("parentFolderRid"))  # type: ignore[literal-required]
    """
    The parent folder Resource Identifier (RID). For Projects, this will be the Space RID and for Spaces,
    this value will be the root folder (`ri.compass.main.folder.0`).
    """

    display_name: ResourceDisplayName = pydantic.Field(alias=str("displayName"))  # type: ignore[literal-required]


class ReplaceProjectRequest(core.ModelBase):
    """ReplaceProjectRequest"""

    display_name: ResourceDisplayName = pydantic.Field(alias=str("displayName"))  # type: ignore[literal-required]
    """The display name of the Project. Must be unique and cannot contain a /"""

    description: typing.Optional[str] = None
    """The description associated with the Project."""


class ReplaceSpaceRequest(core.ModelBase):
    """ReplaceSpaceRequest"""

    usage_account_rid: typing.Optional[UsageAccountRid] = pydantic.Field(alias=str("usageAccountRid"), default=None)  # type: ignore[literal-required]
    """The RID of the Usage Account for this Space. Resource usage for projects in this space will accrue to this Usage Account by default. If not provided, the default Usage Account for this Enrollment will be used."""

    display_name: ResourceDisplayName = pydantic.Field(alias=str("displayName"))  # type: ignore[literal-required]
    description: typing.Optional[str] = None
    """The description of the Space."""

    default_role_set_id: typing.Optional[core_models.RoleSetId] = pydantic.Field(alias=str("defaultRoleSetId"), default=None)  # type: ignore[literal-required]
    """The ID of the default Role Set for this Space, which defines the set of roles that Projects in this Space must use. If not provided, the default Role Set for Projects will be used."""

    resource_queue_rid: typing.Optional[ResourceQueueRid] = pydantic.Field(alias=str("resourceQueueRid"), default=None)  # type: ignore[literal-required]
    """The RID of the default Resource Queue for new Projects in this Space. If omitted when creating a Space, Project creation can fail on enrollments with resource queues enabled. If omitted when replacing a Space, the existing queue is preserved."""


class Resource(core.ModelBase):
    """Resource"""

    rid: ResourceRid
    display_name: ResourceDisplayName = pydantic.Field(alias=str("displayName"))  # type: ignore[literal-required]
    """The display name of the resource"""

    description: typing.Optional[str] = None
    """The description of the resource"""

    documentation: typing.Optional[str] = None
    """The documentation associated with the resource"""

    path: ResourcePath
    """The full path to the resource, including the resource name itself"""

    type: ResourceType
    """The type of the resource derived from the Resource Identifier (RID)."""

    created_by: core_models.CreatedBy = pydantic.Field(alias=str("createdBy"))  # type: ignore[literal-required]
    """The user that created the resource"""

    updated_by: core_models.UpdatedBy = pydantic.Field(alias=str("updatedBy"))  # type: ignore[literal-required]
    """The user that last updated the resource."""

    created_time: core_models.CreatedTime = pydantic.Field(alias=str("createdTime"))  # type: ignore[literal-required]
    """The timestamp that the resource was last created."""

    updated_time: core_models.UpdatedTime = pydantic.Field(alias=str("updatedTime"))  # type: ignore[literal-required]
    """
    The timestamp that the resource was last modified. For folders, this includes any of its descendants. For
    top level folders (spaces and projects), this is not updated by child updates for performance reasons.
    """

    trash_status: TrashStatus = pydantic.Field(alias=str("trashStatus"))  # type: ignore[literal-required]
    """
    The trash status of the resource. If trashed, this could either be because the resource itself has been
    trashed or because one of its ancestors has been trashed.
    """

    parent_folder_rid: FolderRid = pydantic.Field(alias=str("parentFolderRid"))  # type: ignore[literal-required]
    """The parent folder Resource Identifier (RID). For projects, this will be the Space RID."""

    project_rid: ProjectRid = pydantic.Field(alias=str("projectRid"))  # type: ignore[literal-required]
    """
    The Project Resource Identifier (RID) that the resource lives in. If the resource itself is a
    Project, this value will still be populated with the Project RID.
    """

    space_rid: SpaceRid = pydantic.Field(alias=str("spaceRid"))  # type: ignore[literal-required]
    """The Space Resource Identifier (RID) that the resource lives in."""


ResourceDisplayName: typing_extensions.TypeAlias = str
"""The display name of the resource"""


ResourcePath: typing_extensions.TypeAlias = str
"""The full path to the resource, including the resource name itself"""


ResourceQueueRid: typing_extensions.TypeAlias = core.RID
"""The unique resource identifier (RID) of a Resource Queue."""


ResourceRid: typing_extensions.TypeAlias = core.RID
"""The unique resource identifier (RID) of a resource."""


class ResourceRole(core.ModelBase):
    """ResourceRole"""

    resource_role_principal: ResourceRolePrincipal = pydantic.Field(alias=str("resourceRolePrincipal"))  # type: ignore[literal-required]
    role_id: core_models.RoleId = pydantic.Field(alias=str("roleId"))  # type: ignore[literal-required]


class ResourceRoleIdentifier(core.ModelBase):
    """A role grant on a resource for add/remove operations that doesn't require specifying the principal type."""

    resource_role_principal: ResourceRolePrincipalIdentifier = pydantic.Field(alias=str("resourceRolePrincipal"))  # type: ignore[literal-required]
    role_id: core_models.RoleId = pydantic.Field(alias=str("roleId"))  # type: ignore[literal-required]


ResourceRolePrincipal: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union["PrincipalWithId", "Everyone"], pydantic.Field(discriminator="type")
]
"""ResourceRolePrincipal"""


ResourceRolePrincipalIdentifier: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union["PrincipalIdOnly", "Everyone"], pydantic.Field(discriminator="type")
]
"""A principal for resource role operations that doesn't require specifying the principal type."""


class ResourceTag(core.ModelBase):
    """ResourceTag"""

    tag_rid: TagRid = pydantic.Field(alias=str("tagRid"))  # type: ignore[literal-required]
    display_name: ResourceTagDisplayName = pydantic.Field(alias=str("displayName"))  # type: ignore[literal-required]
    """The display name of the tag, qualified by its category as `{category}:{tag}`."""


ResourceTagDisplayName: typing_extensions.TypeAlias = str
"""The display name of the tag, qualified by its category as `{category}:{tag}`."""


ResourceType: typing_extensions.TypeAlias = pydantic.SkipValidation[
    typing.Literal[
        "AIP_PROFILE",
        "AIP_AGENTS_AGENT",
        "AIP_AGENTS_SESSION",
        "AIP_ASSIST_FLOW_CAPTURE",
        "AIP_ASSIST_WALKTHROUGH",
        "ARTIFACTS_REPOSITORY",
        "BELLASO_CIPHER_CHANNEL",
        "BELLASO_CIPHER_LICENSE",
        "BLACKSMITH_DOCUMENT",
        "BLOBSTER_ARCHIVE",
        "BLOBSTER_AUDIO",
        "BLOBSTER_BLOB",
        "BLOBSTER_CODE",
        "BLOBSTER_CONFIGURATION",
        "BLOBSTER_DOCUMENT",
        "BLOBSTER_IMAGE",
        "BLOBSTER_JUPYTERNOTEBOOK",
        "BLOBSTER_PDF",
        "BLOBSTER_PRESENTATION",
        "BLOBSTER_SPREADSHEET",
        "BLOBSTER_VIDEO",
        "BLOBSTER_XML",
        "CARBON_WORKSPACE",
        "COMPASS_FOLDER",
        "COMPASS_WEB_LINK",
        "CONTOUR_ANALYSIS",
        "DATA_HEALTH_MONITORING_VIEW",
        "DECISIONS_EXPLORATION",
        "DREDDIE_PIPELINE",
        "EDDIE_LOGIC",
        "EDDIE_PIPELINE",
        "FFORMS_FORM",
        "FLOW_WORKFLOW",
        "FOUNDRY_DATASET",
        "FOUNDRY_DEPLOYED_APP",
        "FOUNDRY_ACADEMY_TUTORIAL",
        "FOUNDRY_CONTAINER_SERVICE_CONTAINER",
        "FOUNDRY_ML_OBJECTIVE",
        "FOUNDRY_TEMPLATES_TEMPLATE",
        "FUSION_DOCUMENT",
        "GEOTIME_CATALOG_INTEGRATION",
        "GPS_VIEW",
        "HUBBLE_EXPLORATION_LAYOUT",
        "HYPERAUTO_INTEGRATION",
        "LOGIC_FLOWS_CONNECTED_FLOW",
        "MACHINERY_DOCUMENT",
        "MAGRITTE_AGENT",
        "MAGRITTE_DRIVER",
        "MAGRITTE_EXPORT",
        "MAGRITTE_SOURCE",
        "MARKETPLACE_BLOCK_SET_INSTALLATION",
        "MARKETPLACE_BLOCK_SET_REPO",
        "MARKETPLACE_LOCAL",
        "MARKETPLACE_REMOTE_STORE",
        "MIO_MEDIA_SET",
        "MODELS_MODEL",
        "MODELS_MODEL_VERSION",
        "MONOCLE_GRAPH",
        "NOTEPAD_NOTEPAD",
        "NOTEPAD_NOTEPAD_TEMPLATE",
        "OBJECT_SENTINEL_MONITOR",
        "OBJECT_SET_VERSIONED_OBJECT_SET",
        "OPUS_GRAPH",
        "OPUS_GRAPH_TEMPLATE",
        "OPUS_MAP",
        "OPUS_MAP_LAYER",
        "OPUS_MAP_TEMPLATE",
        "OPUS_SEARCH_AROUND",
        "QUIVER_ANALYSIS",
        "QUIVER_ARTIFACT",
        "QUIVER_DASHBOARD",
        "QUIVER_FUNCTION",
        "QUIVER_OBJECT_SET_PATH",
        "REPORT_REPORT",
        "SLATE_DOCUMENT",
        "SOLUTION_DESIGN_DIAGRAM",
        "STEMMA_REPOSITORY",
        "TABLES_TABLE",
        "TAURUS_WORKFLOW",
        "THIRD_PARTY_APPLICATIONS_APPLICATION",
        "TIME_SERIES_CATALOG_SYNC",
        "VECTOR_TEMPLATE",
        "VECTOR_WORKBOOK",
        "WORKSHOP_MODULE",
        "WORKSHOP_STATE",
    ]
]

"""The type of the resource derived from the Resource Identifier (RID)."""


class Space(core.ModelBase):
    """Space"""

    rid: SpaceRid
    display_name: ResourceDisplayName = pydantic.Field(alias=str("displayName"))  # type: ignore[literal-required]
    description: typing.Optional[str] = None
    """The description of the Space."""

    path: ResourcePath
    file_system_id: FileSystemId = pydantic.Field(alias=str("fileSystemId"))  # type: ignore[literal-required]
    """The ID of the Filesystem for this Space, which is where the contents of the Space are stored. If not provided, the default Filesystem for this Enrollment will be used."""

    usage_account_rid: UsageAccountRid = pydantic.Field(alias=str("usageAccountRid"))  # type: ignore[literal-required]
    """The RID of the Usage Account for this Space. Resource usage for projects in this space will accrue to this Usage Account by default. If not provided, the default Usage Account for this Enrollment will be used."""

    resource_queue_rid: typing.Optional[ResourceQueueRid] = pydantic.Field(alias=str("resourceQueueRid"), default=None)  # type: ignore[literal-required]
    """The RID of the default Resource Queue for new Projects in this Space. If omitted when creating a Space, Project creation can fail on enrollments with resource queues enabled. If omitted when replacing a Space, the existing queue is preserved."""

    organizations: typing.List[core_models.OrganizationRid]
    """The list of Organizations that are provisioned access to this Space. In order to access this Space, a user must be a member of at least one of these Organizations."""

    deletion_policy_organizations: typing.List[core_models.OrganizationRid] = pydantic.Field(alias=str("deletionPolicyOrganizations"))  # type: ignore[literal-required]
    """By default, this Space will use a Last Out deletion policy, meaning that this Space and its projects will be deleted when the last Organization listed here is deleted. Only Organizations in the Space's Enrollment can be included here."""

    default_role_set_id: core_models.RoleSetId = pydantic.Field(alias=str("defaultRoleSetId"))  # type: ignore[literal-required]
    """The ID of the default Role Set for this Space, which defines the set of roles that Projects in this Space must use. If not provided, the default Role Set for Projects will be used."""

    space_maven_identifier: typing.Optional[SpaceMavenIdentifier] = pydantic.Field(alias=str("spaceMavenIdentifier"), default=None)  # type: ignore[literal-required]
    """The maven identifier used as the prefix to the maven coordinate that uniquely identifies resources published from this space. This is only present if configured in control panel in the space settings."""


SpaceMavenIdentifier: typing_extensions.TypeAlias = str
"""The maven identifier used as the prefix to the maven coordinate that uniquely identifies resources published from this space."""


SpaceRid: typing_extensions.TypeAlias = core.RID
"""The unique resource identifier (RID) of a Space."""


TagRid: typing_extensions.TypeAlias = core.RID
"""The unique resource identifier (RID) of a Tag."""


TrashStatus: typing_extensions.TypeAlias = typing.Literal[
    "DIRECTLY_TRASHED", "ANCESTOR_TRASHED", "NOT_TRASHED"
]
"""
Values:
  - **DIRECTLY_TRASHED**: The resource was specifically trashed by a user. It can be restored directly.
  - **ANCESTOR_TRASHED**: A folder that contains this resource was trashed by a user. Restoring this resource requires restoring the original folder.
  - **NOT_TRASHED**: The default status of resources.
"""


UsageAccountRid: typing_extensions.TypeAlias = core.RID
"""The unique resource identifier (RID) of the usage account that will be used as a default on project creation."""


core.resolve_forward_references_in_module(__name__)

__all__ = [
    "AccessRequirements",
    "AddExternalResourceReferenceRequest",
    "AddFilesystemResourceReferenceRequest",
    "AddMarkingsRequest",
    "AddOrganizationsRequest",
    "AddProjectResourceReferencesRequest",
    "AddResourceReferenceRequest",
    "AddResourceRolesRequest",
    "AddResourceTagsRequest",
    "CreateFolderRequest",
    "CreateProjectFromTemplateRequest",
    "CreateProjectRequest",
    "CreateSpaceRequest",
    "Everyone",
    "FileSystemId",
    "Folder",
    "FolderRid",
    "FolderType",
    "GetByPathResourcesBatchRequestElement",
    "GetByPathResourcesBatchResponse",
    "GetFoldersBatchRequestElement",
    "GetFoldersBatchResponse",
    "GetRecentlyViewedResponse",
    "GetResourcesBatchRequestElement",
    "GetResourcesBatchResponse",
    "IsDirectlyApplied",
    "ListChildrenOfFolderResponse",
    "ListMarkingsOfResourceResponse",
    "ListOrganizationsOfProjectResponse",
    "ListProjectResourceReferencesResponse",
    "ListResourceRolesResponse",
    "ListResourceTagsResponse",
    "ListSpacesResponse",
    "Marking",
    "Organization",
    "PrincipalIdOnly",
    "PrincipalWithId",
    "Project",
    "ProjectExternalResourceReference",
    "ProjectFilesystemResourceReference",
    "ProjectResourceLevelRoleGrantsAllowed",
    "ProjectResourceReference",
    "ProjectResourceReferenceType",
    "ProjectResourceReferenceUnion",
    "ProjectRid",
    "ProjectTemplateRid",
    "ProjectTemplateVariableId",
    "ProjectTemplateVariableValue",
    "RecentlyViewedLimit",
    "RecentlyViewedResource",
    "RemoveMarkingsRequest",
    "RemoveOrganizationsRequest",
    "RemoveProjectResourceReferencesRequest",
    "RemoveResourceRolesRequest",
    "RemoveResourceTagsRequest",
    "ReplaceFolderRequest",
    "ReplaceProjectRequest",
    "ReplaceSpaceRequest",
    "Resource",
    "ResourceDisplayName",
    "ResourcePath",
    "ResourceQueueRid",
    "ResourceRid",
    "ResourceRole",
    "ResourceRoleIdentifier",
    "ResourceRolePrincipal",
    "ResourceRolePrincipalIdentifier",
    "ResourceTag",
    "ResourceTagDisplayName",
    "ResourceType",
    "Space",
    "SpaceMavenIdentifier",
    "SpaceRid",
    "TagRid",
    "TrashStatus",
    "UsageAccountRid",
]
