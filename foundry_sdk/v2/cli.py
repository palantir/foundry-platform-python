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

import dataclasses
import io
import json
import os
import typing
from datetime import date as Date
from datetime import datetime

import click

from foundry_sdk import EnvironmentNotConfigured
from foundry_sdk import UserTokenAuth
from foundry_sdk.v2 import FoundryClient


@dataclasses.dataclass
class _Context:
    obj: FoundryClient


def get_from_environ(key: str) -> str:
    value = os.environ.get(key)
    if value is None:
        raise EnvironmentNotConfigured(f"Please set {key} using `export {key}=<{key}>`")

    return value


@click.group()  # type: ignore
@click.pass_context  # type: ignore
def cli(ctx: _Context):
    """An experimental CLI for the Foundry API"""
    ctx.obj = FoundryClient(
        auth=UserTokenAuth(token=get_from_environ("FOUNDRY_TOKEN")),
        hostname=get_from_environ("FOUNDRY_HOSTNAME"),
    )


@cli.group("admin")
def admin():
    pass


@admin.group("user")
def admin_user():
    pass


@admin_user.command("delete")
@click.argument("user_id", type=str, required=True)
@click.pass_obj
def admin_user_op_delete(
    client: FoundryClient,
    user_id: str,
):
    """
    Delete the User with the specified id.
    """
    result = client.admin.User.delete(
        user_id=user_id,
    )
    click.echo(repr(result))


@admin_user.command("get")
@click.argument("user_id", type=str, required=True)
@click.option("--status", type=click.Choice(["ACTIVE", "DELETED"]), required=False, help="""""")
@click.pass_obj
def admin_user_op_get(
    client: FoundryClient,
    user_id: str,
    status: typing.Optional[typing.Literal["ACTIVE", "DELETED"]],
):
    """
    Get the User with the specified id.
    """
    result = client.admin.User.get(
        user_id=user_id,
        status=status,
    )
    click.echo(repr(result))


@admin_user.command("get_batch")
@click.argument("body", type=str, required=True)
@click.pass_obj
def admin_user_op_get_batch(
    client: FoundryClient,
    body: str,
):
    """
    Execute multiple get requests on User.

    The maximum batch size for this endpoint is 500.
    """
    result = client.admin.User.get_batch(
        body=json.loads(body),
    )
    click.echo(repr(result))


@admin_user.command("get_current")
@click.pass_obj
def admin_user_op_get_current(
    client: FoundryClient,
):
    """ """
    result = client.admin.User.get_current()
    click.echo(repr(result))


@admin_user.command("get_markings")
@click.argument("user_id", type=str, required=True)
@click.pass_obj
def admin_user_op_get_markings(
    client: FoundryClient,
    user_id: str,
):
    """
    Retrieve Markings that the user is currently a member of.
    """
    result = client.admin.User.get_markings(
        user_id=user_id,
    )
    click.echo(repr(result))


@admin_user.command("list")
@click.option("--include", type=click.Choice(["ACTIVE", "DELETED"]), required=False, help="""""")
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.pass_obj
def admin_user_op_list(
    client: FoundryClient,
    include: typing.Optional[typing.Literal["ACTIVE", "DELETED"]],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    Lists all Users.

    This is a paged endpoint. Each page may be smaller or larger than the requested page size. However, it is guaranteed that if there are more results available, the `nextPageToken` field will be populated. To get the next page, make the same request again, but set the value of the `pageToken` query parameter to be value of the `nextPageToken` value of the previous response. If there is no `nextPageToken` field in the response, you are on the last page.
    """
    result = client.admin.User.list(
        include=include,
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@admin_user.command("profile_picture")
@click.argument("user_id", type=str, required=True)
@click.pass_obj
def admin_user_op_profile_picture(
    client: FoundryClient,
    user_id: str,
):
    """ """
    result = client.admin.User.profile_picture(
        user_id=user_id,
    )
    click.echo(repr(result))


@admin_user.command("revoke_all_tokens")
@click.argument("user_id", type=str, required=True)
@click.pass_obj
def admin_user_op_revoke_all_tokens(
    client: FoundryClient,
    user_id: str,
):
    """
    Invalidate all previously issued authentication tokens for the user including active browser sessions and long-lived
    development tokens. If the user has active sessions in a browser, this will force re-authentication.

    Previously issued authentication tokens may not appear as explicitly revoked but they will not be considered valid when
    used to authenticate requests. The invalidation may not take effect immediately, but will take effect within a couple of minutes.

    The caller must have permission to manage users for the target user's organization.

    """
    result = client.admin.User.revoke_all_tokens(
        user_id=user_id,
    )
    click.echo(repr(result))


@admin_user.command("search")
@click.option("--where", type=str, required=True, help="""""")
@click.option("--page_size", type=int, required=False, help="""""")
@click.option("--page_token", type=str, required=False, help="""""")
@click.pass_obj
def admin_user_op_search(
    client: FoundryClient,
    where: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    Perform a case-insensitive prefix search for active users based on username, given name and family name.
    Deleted users are not included in results. To list deleted users, use the `list` endpoint with `include=DELETED`.

    """
    result = client.admin.User.search(
        where=json.loads(where),
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@admin_user.group("group_membership")
def admin_user_group_membership():
    pass


@admin_user_group_membership.command("list")
@click.argument("user_id", type=str, required=True)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.option(
    "--transitive",
    type=bool,
    required=False,
    help="""When true, includes the transitive memberships of the Groups the User is a member of. For example, say the
User is a member of Group A, and Group A is a member of Group B. If `transitive=false` only Group A will
be returned, but if `transitive=true` then Groups A and B will be returned. This
will recursively resolve Groups through all layers of nesting.

Defaults to false.
""",
)
@click.pass_obj
def admin_user_group_membership_op_list(
    client: FoundryClient,
    user_id: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    transitive: typing.Optional[bool],
):
    """
    Lists all Groups a given User is a member of.

    This is a paged endpoint. Each page may be smaller or larger than the requested page size. However,
    it is guaranteed that if there are more results available, the `nextPageToken` field will be populated.
    To get the next page, make the same request again, but set the value of the `pageToken` query parameter
    to be value of the `nextPageToken` value of the previous response. If there is no `nextPageToken` field
    in the response, you are on the last page.

    """
    result = client.admin.User.GroupMembership.list(
        user_id=user_id,
        page_size=page_size,
        page_token=page_token,
        transitive=transitive,
    )
    click.echo(repr(result))


@admin_user.group("user_provider_info")
def admin_user_user_provider_info():
    pass


@admin_user_user_provider_info.command("get")
@click.argument("user_id", type=str, required=True)
@click.pass_obj
def admin_user_user_provider_info_op_get(
    client: FoundryClient,
    user_id: str,
):
    """
    Get the UserProviderInfo.
    """
    result = client.admin.User.ProviderInfo.get(
        user_id=user_id,
    )
    click.echo(repr(result))


@admin_user_user_provider_info.command("replace")
@click.argument("user_id", type=str, required=True)
@click.option(
    "--provider_id",
    type=str,
    required=True,
    help="""The ID of the User in the external authentication provider. This value is determined by the authentication provider.
At most one User can have a given provider ID in a given Realm.
""",
)
@click.pass_obj
def admin_user_user_provider_info_op_replace(
    client: FoundryClient,
    user_id: str,
    provider_id: str,
):
    """
    Replace the UserProviderInfo.
    """
    result = client.admin.User.ProviderInfo.replace(
        user_id=user_id,
        provider_id=provider_id,
    )
    click.echo(repr(result))


@admin.group("role")
def admin_role():
    pass


@admin_role.command("get")
@click.argument("role_id", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_role_op_get(
    client: FoundryClient,
    role_id: str,
    preview: typing.Optional[bool],
):
    """
    Get the Role with the specified id.
    """
    result = client.admin.Role.get(
        role_id=role_id,
        preview=preview,
    )
    click.echo(repr(result))


@admin_role.command("get_batch")
@click.argument("body", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_role_op_get_batch(
    client: FoundryClient,
    body: str,
    preview: typing.Optional[bool],
):
    """
    Execute multiple get requests on Role.

    The maximum batch size for this endpoint is 500.
    """
    result = client.admin.Role.get_batch(
        body=json.loads(body),
        preview=preview,
    )
    click.echo(repr(result))


@admin.group("organization")
def admin_organization():
    pass


@admin_organization.command("create")
@click.option(
    "--administrators",
    type=str,
    required=True,
    help="""The initial administrators of the Organization. At least one principal must be provided.
""",
)
@click.option(
    "--enrollment_rid",
    type=str,
    required=True,
    help="""The RID of the Enrollment that this Organization belongs to. This must be provided.
""",
)
@click.option("--name", type=str, required=True, help="""""")
@click.option("--description", type=str, required=False, help="""""")
@click.option(
    "--host",
    type=str,
    required=False,
    help="""The primary host name of the Organization. This should be used when constructing URLs for users of this
Organization.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_organization_op_create(
    client: FoundryClient,
    administrators: str,
    enrollment_rid: str,
    name: str,
    description: typing.Optional[str],
    host: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Creates a new Organization.
    """
    result = client.admin.Organization.create(
        administrators=json.loads(administrators),
        enrollment_rid=enrollment_rid,
        name=name,
        description=description,
        host=host,
        preview=preview,
    )
    click.echo(repr(result))


@admin_organization.command("get")
@click.argument("organization_rid", type=str, required=True)
@click.pass_obj
def admin_organization_op_get(
    client: FoundryClient,
    organization_rid: str,
):
    """
    Get the Organization with the specified rid.
    """
    result = client.admin.Organization.get(
        organization_rid=organization_rid,
    )
    click.echo(repr(result))


@admin_organization.command("list_available_roles")
@click.argument("organization_rid", type=str, required=True)
@click.pass_obj
def admin_organization_op_list_available_roles(
    client: FoundryClient,
    organization_rid: str,
):
    """
    List all roles that can be assigned to a principal for the given Organization.

    """
    result = client.admin.Organization.list_available_roles(
        organization_rid=organization_rid,
    )
    click.echo(repr(result))


@admin_organization.command("replace")
@click.argument("organization_rid", type=str, required=True)
@click.option("--name", type=str, required=True, help="""""")
@click.option("--description", type=str, required=False, help="""""")
@click.option(
    "--host",
    type=str,
    required=False,
    help="""The primary host name of the Organization. This should be used when constructing URLs for users of this
Organization.
""",
)
@click.pass_obj
def admin_organization_op_replace(
    client: FoundryClient,
    organization_rid: str,
    name: str,
    description: typing.Optional[str],
    host: typing.Optional[str],
):
    """
    Replace the Organization with the specified rid.
    """
    result = client.admin.Organization.replace(
        organization_rid=organization_rid,
        name=name,
        description=description,
        host=host,
    )
    click.echo(repr(result))


@admin_organization.group("organization_guest_member")
def admin_organization_organization_guest_member():
    pass


@admin_organization_organization_guest_member.command("add")
@click.argument("organization_rid", type=str, required=True)
@click.option("--principal_ids", type=str, required=True, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_organization_organization_guest_member_op_add(
    client: FoundryClient,
    organization_rid: str,
    principal_ids: str,
    preview: typing.Optional[bool],
):
    """
    Adds principals as guest members of an Organization. Attempting to add a primary member through this endpoint will not add the principal as a guest, but will still return a successful response.

    """
    result = client.admin.Organization.OrganizationGuestMember.add(
        organization_rid=organization_rid,
        principal_ids=json.loads(principal_ids),
        preview=preview,
    )
    click.echo(repr(result))


@admin_organization_organization_guest_member.command("list")
@click.argument("organization_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_organization_organization_guest_member_op_list(
    client: FoundryClient,
    organization_rid: str,
    preview: typing.Optional[bool],
):
    """
    Lists all guest members of an Organization.

    """
    result = client.admin.Organization.OrganizationGuestMember.list(
        organization_rid=organization_rid,
        preview=preview,
    )
    click.echo(repr(result))


@admin_organization_organization_guest_member.command("remove")
@click.argument("organization_rid", type=str, required=True)
@click.option("--principal_ids", type=str, required=True, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_organization_organization_guest_member_op_remove(
    client: FoundryClient,
    organization_rid: str,
    principal_ids: str,
    preview: typing.Optional[bool],
):
    """
    Removes principals from being guest members of an Organization. Attempting to remove a primary member through this endpoint will not remove the primary member, but will still return a successful response.

    """
    result = client.admin.Organization.OrganizationGuestMember.remove(
        organization_rid=organization_rid,
        principal_ids=json.loads(principal_ids),
        preview=preview,
    )
    click.echo(repr(result))


@admin_organization.group("organization_role_assignment")
def admin_organization_organization_role_assignment():
    pass


@admin_organization_organization_role_assignment.command("add")
@click.argument("organization_rid", type=str, required=True)
@click.option("--role_assignments", type=str, required=True, help="""""")
@click.pass_obj
def admin_organization_organization_role_assignment_op_add(
    client: FoundryClient,
    organization_rid: str,
    role_assignments: str,
):
    """
    Assign roles to principals for the given Organization. At most 100 role assignments can be added in a single request.

    """
    result = client.admin.Organization.OrganizationRoleAssignment.add(
        organization_rid=organization_rid,
        role_assignments=json.loads(role_assignments),
    )
    click.echo(repr(result))


@admin_organization_organization_role_assignment.command("list")
@click.argument("organization_rid", type=str, required=True)
@click.pass_obj
def admin_organization_organization_role_assignment_op_list(
    client: FoundryClient,
    organization_rid: str,
):
    """
    List all principals who are assigned a role for the given Organization.

    """
    result = client.admin.Organization.OrganizationRoleAssignment.list(
        organization_rid=organization_rid,
    )
    click.echo(repr(result))


@admin_organization_organization_role_assignment.command("remove")
@click.argument("organization_rid", type=str, required=True)
@click.option("--role_assignments", type=str, required=True, help="""""")
@click.pass_obj
def admin_organization_organization_role_assignment_op_remove(
    client: FoundryClient,
    organization_rid: str,
    role_assignments: str,
):
    """
    Remove roles from principals for the given Organization. At most 100 role assignments can be removed in a single request.

    """
    result = client.admin.Organization.OrganizationRoleAssignment.remove(
        organization_rid=organization_rid,
        role_assignments=json.loads(role_assignments),
    )
    click.echo(repr(result))


@admin.group("marking_category_permissions")
def admin_marking_category_permissions():
    pass


@admin.group("marking_category")
def admin_marking_category():
    pass


@admin_marking_category.command("create")
@click.option("--description", type=str, required=True, help="""""")
@click.option(
    "--initial_permissions",
    type=str,
    required=True,
    help="""The initial permissions for the Marking Category. This can be changed later through MarkingCategoryPermission operations.
The provided permissions must include at least one ADMINISTER role assignment.

WARNING: If you do not list your own principal ID or the ID of a Group that you are a member of as an
ADMINISTER, you will create a Marking Category that you cannot administer.
""",
)
@click.option("--name", type=str, required=True, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_marking_category_op_create(
    client: FoundryClient,
    description: str,
    initial_permissions: str,
    name: str,
    preview: typing.Optional[bool],
):
    """
    Creates a new MarkingCategory.
    """
    result = client.admin.MarkingCategory.create(
        description=description,
        initial_permissions=json.loads(initial_permissions),
        name=name,
        preview=preview,
    )
    click.echo(repr(result))


@admin_marking_category.command("get")
@click.argument("marking_category_id", type=str, required=True)
@click.pass_obj
def admin_marking_category_op_get(
    client: FoundryClient,
    marking_category_id: str,
):
    """
    Get the MarkingCategory with the specified id.
    """
    result = client.admin.MarkingCategory.get(
        marking_category_id=marking_category_id,
    )
    click.echo(repr(result))


@admin_marking_category.command("list")
@click.option(
    "--include_deleted",
    type=bool,
    required=False,
    help="""Whether to include deleted Marking Categories. Defaults to true when omitted.""",
)
@click.option(
    "--marking_type",
    type=click.Choice(["MANDATORY", "CBAC"]),
    required=False,
    help="""The marking type of the Marking Categories to return. Defaults to all marking types when omitted.""",
)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.pass_obj
def admin_marking_category_op_list(
    client: FoundryClient,
    include_deleted: typing.Optional[bool],
    marking_type: typing.Optional[typing.Literal["MANDATORY", "CBAC"]],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    Default page size 100. Maximum page size 1000.
    """
    result = client.admin.MarkingCategory.list(
        include_deleted=include_deleted,
        marking_type=marking_type,
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@admin_marking_category.command("replace")
@click.argument("marking_category_id", type=str, required=True)
@click.option("--description", type=str, required=True, help="""""")
@click.option("--name", type=str, required=True, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_marking_category_op_replace(
    client: FoundryClient,
    marking_category_id: str,
    description: str,
    name: str,
    preview: typing.Optional[bool],
):
    """
    Replace the MarkingCategory with the specified id.
    """
    result = client.admin.MarkingCategory.replace(
        marking_category_id=marking_category_id,
        description=description,
        name=name,
        preview=preview,
    )
    click.echo(repr(result))


@admin.group("marking")
def admin_marking():
    pass


@admin_marking.command("canonicalize")
@click.option("--marking_ids", type=str, required=True, help="""The marking IDs to canonicalize.""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_marking_op_canonicalize(
    client: FoundryClient,
    marking_ids: str,
    preview: typing.Optional[bool],
):
    """
    Returns a canonical set of CBAC marking IDs for the supplied markings. Requires permission to view
    classification markings.

    """
    result = client.admin.Marking.canonicalize(
        marking_ids=json.loads(marking_ids),
        preview=preview,
    )
    click.echo(repr(result))


@admin_marking.command("create")
@click.option("--category_id", type=str, required=True, help="""""")
@click.option(
    "--initial_members",
    type=str,
    required=True,
    help="""Users and Groups that will be able to view resources protected by this Marking. This can be changed later through the MarkingMember operations.
""",
)
@click.option(
    "--initial_role_assignments",
    type=str,
    required=True,
    help="""The initial roles that will be assigned when the Marking is created. At least one ADMINISTER role must be
provided. This can be changed later through the MarkingRoleAssignment operations.

WARNING: If you do not include your own principal ID or the ID of a Group that you are a member of,
you will create a Marking that you cannot administer.
""",
)
@click.option("--name", type=str, required=True, help="""""")
@click.option("--description", type=str, required=False, help="""""")
@click.pass_obj
def admin_marking_op_create(
    client: FoundryClient,
    category_id: str,
    initial_members: str,
    initial_role_assignments: str,
    name: str,
    description: typing.Optional[str],
):
    """
    Creates a new Marking.
    """
    result = client.admin.Marking.create(
        category_id=category_id,
        initial_members=json.loads(initial_members),
        initial_role_assignments=json.loads(initial_role_assignments),
        name=name,
        description=description,
    )
    click.echo(repr(result))


@admin_marking.command("flatten")
@click.option(
    "--marking_expressions",
    type=str,
    required=True,
    help="""The expressions to flatten, in result order.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_marking_op_flatten(
    client: FoundryClient,
    marking_expressions: str,
    preview: typing.Optional[bool],
):
    """
    Flattens up to 1,000 marking expressions. For each expression, returns a set of markings with the same
    access requirement, or a stricter one if an exact flat representation is unavailable. You must have
    permission to view every input marking. Each clause must contain markings from one category; a clause
    in a conjunctive category must contain exactly one marking.

    """
    result = client.admin.Marking.flatten(
        marking_expressions=json.loads(marking_expressions),
        preview=preview,
    )
    click.echo(repr(result))


@admin_marking.command("get")
@click.argument("marking_id", type=str, required=True)
@click.pass_obj
def admin_marking_op_get(
    client: FoundryClient,
    marking_id: str,
):
    """
    Get the Marking with the specified id.
    """
    result = client.admin.Marking.get(
        marking_id=marking_id,
    )
    click.echo(repr(result))


@admin_marking.command("get_batch")
@click.argument("body", type=str, required=True)
@click.pass_obj
def admin_marking_op_get_batch(
    client: FoundryClient,
    body: str,
):
    """
    Execute multiple get requests on Marking.

    The maximum batch size for this endpoint is 500.
    """
    result = client.admin.Marking.get_batch(
        body=json.loads(body),
    )
    click.echo(repr(result))


@admin_marking.command("list")
@click.option(
    "--category_ids",
    type=str,
    required=False,
    help="""Only return Markings in one of these Marking Categories. Returns Markings in all Marking Categories
when empty. Marking Category IDs that do not exist or that the token cannot view match no Markings.
""",
)
@click.option(
    "--include_deleted",
    type=bool,
    required=False,
    help="""Whether to include deleted Markings. Defaults to true when omitted.""",
)
@click.option(
    "--marking_type",
    type=click.Choice(["MANDATORY", "CBAC"]),
    required=False,
    help="""The marking type of the Markings to return. Defaults to all marking types
when omitted.
""",
)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.option(
    "--roles",
    type=str,
    required=False,
    help="""Only return Markings on which the token holds all of these roles. Returns Markings regardless of
role when empty.
""",
)
@click.pass_obj
def admin_marking_op_list(
    client: FoundryClient,
    category_ids: typing.Optional[str],
    include_deleted: typing.Optional[bool],
    marking_type: typing.Optional[typing.Literal["MANDATORY", "CBAC"]],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    roles: typing.Optional[str],
):
    """
    Default page size 100. Maximum page size 1000.
    """
    result = client.admin.Marking.list(
        category_ids=None if category_ids is None else json.loads(category_ids),
        include_deleted=include_deleted,
        marking_type=marking_type,
        page_size=page_size,
        page_token=page_token,
        roles=None if roles is None else json.loads(roles),
    )
    click.echo(repr(result))


@admin_marking.command("parse_classifications")
@click.option(
    "--classification_strings",
    type=str,
    required=True,
    help="""The classification strings to parse, e.g. `MTS//MNF`. Requests must contain between 1 and 1000 entries.
Duplicate entries count toward this limit but are parsed only once. An empty list returns a
`MissingBatchRequest` error, and more than 1000 entries returns a `BatchRequestSizeExceededLimit` error.
""",
)
@click.pass_obj
def admin_marking_op_parse_classifications(
    client: FoundryClient,
    classification_strings: str,
):
    """
    Parses classification marking strings (e.g. `MTS//MNF`) into their component marking IDs.
    Strings that cannot be parsed are returned in `errors` with a human-readable message.

    """
    result = client.admin.Marking.parse_classifications(
        classification_strings=json.loads(classification_strings),
    )
    click.echo(repr(result))


@admin_marking.command("replace")
@click.argument("marking_id", type=str, required=True)
@click.option("--name", type=str, required=True, help="""""")
@click.option("--description", type=str, required=False, help="""""")
@click.pass_obj
def admin_marking_op_replace(
    client: FoundryClient,
    marking_id: str,
    name: str,
    description: typing.Optional[str],
):
    """
    Replace the Marking with the specified id.
    """
    result = client.admin.Marking.replace(
        marking_id=marking_id,
        name=name,
        description=description,
    )
    click.echo(repr(result))


@admin_marking.group("marking_role_assignment")
def admin_marking_marking_role_assignment():
    pass


@admin_marking_marking_role_assignment.command("add")
@click.argument("marking_id", type=str, required=True)
@click.option("--role_assignments", type=str, required=True, help="""""")
@click.pass_obj
def admin_marking_marking_role_assignment_op_add(
    client: FoundryClient,
    marking_id: str,
    role_assignments: str,
):
    """
    Adds role assignments for the given Marking. For Organization markings, only the USE and DECLASSIFY
    roles are supported; the ADMINISTER role must be managed via the Organization Role Assignment endpoints.

    """
    result = client.admin.Marking.MarkingRoleAssignment.add(
        marking_id=marking_id,
        role_assignments=json.loads(role_assignments),
    )
    click.echo(repr(result))


@admin_marking_marking_role_assignment.command("list")
@click.argument("marking_id", type=str, required=True)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.pass_obj
def admin_marking_marking_role_assignment_op_list(
    client: FoundryClient,
    marking_id: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    List all principals who are assigned a role for the given Marking. Ignores the `pageSize` parameter.

    """
    result = client.admin.Marking.MarkingRoleAssignment.list(
        marking_id=marking_id,
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@admin_marking_marking_role_assignment.command("remove")
@click.argument("marking_id", type=str, required=True)
@click.option("--role_assignments", type=str, required=True, help="""""")
@click.pass_obj
def admin_marking_marking_role_assignment_op_remove(
    client: FoundryClient,
    marking_id: str,
    role_assignments: str,
):
    """
    Removes role assignments for the given Marking. For Organization markings, only the USE and DECLASSIFY
    roles are supported; the ADMINISTER role must be managed via the Organization Role Assignment endpoints.

    """
    result = client.admin.Marking.MarkingRoleAssignment.remove(
        marking_id=marking_id,
        role_assignments=json.loads(role_assignments),
    )
    click.echo(repr(result))


@admin_marking.group("marking_member")
def admin_marking_marking_member():
    pass


@admin_marking_marking_member.command("add")
@click.argument("marking_id", type=str, required=True)
@click.option("--principal_ids", type=str, required=True, help="""""")
@click.pass_obj
def admin_marking_marking_member_op_add(
    client: FoundryClient,
    marking_id: str,
    principal_ids: str,
):
    """ """
    result = client.admin.Marking.MarkingMember.add(
        marking_id=marking_id,
        principal_ids=json.loads(principal_ids),
    )
    click.echo(repr(result))


@admin_marking_marking_member.command("list")
@click.argument("marking_id", type=str, required=True)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.option(
    "--transitive",
    type=bool,
    required=False,
    help="""When true, includes the transitive members of groups contained within groups that are members of this 
Marking. For example, say the Marking has member Group A, and Group A has member User B. If 
`transitive=false` only Group A will be returned, but if `transitive=true` then Group A and User B 
will be returned. This will recursively resolve Groups through all layers of nesting.

Defaults to false.
""",
)
@click.pass_obj
def admin_marking_marking_member_op_list(
    client: FoundryClient,
    marking_id: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    transitive: typing.Optional[bool],
):
    """
    Lists all principals who can view resources protected by the given Marking. Ignores the `pageSize` parameter.
    Requires `api:admin-write` because only marking administrators can view marking members.

    """
    result = client.admin.Marking.MarkingMember.list(
        marking_id=marking_id,
        page_size=page_size,
        page_token=page_token,
        transitive=transitive,
    )
    click.echo(repr(result))


@admin_marking_marking_member.command("remove")
@click.argument("marking_id", type=str, required=True)
@click.option("--principal_ids", type=str, required=True, help="""""")
@click.pass_obj
def admin_marking_marking_member_op_remove(
    client: FoundryClient,
    marking_id: str,
    principal_ids: str,
):
    """ """
    result = client.admin.Marking.MarkingMember.remove(
        marking_id=marking_id,
        principal_ids=json.loads(principal_ids),
    )
    click.echo(repr(result))


@admin.group("group")
def admin_group():
    pass


@admin_group.command("create")
@click.option(
    "--attributes",
    type=str,
    required=True,
    help="""A map of the Group's attributes. Attributes prefixed with "multipass:" are reserved for internal use by Foundry and are subject to change.""",
)
@click.option("--name", type=str, required=True, help="""The name of the Group.""")
@click.option(
    "--organizations",
    type=str,
    required=True,
    help="""The RIDs of the Organizations whose members can see this group. At least one Organization RID must be listed.
""",
)
@click.option("--description", type=str, required=False, help="""A description of the Group.""")
@click.pass_obj
def admin_group_op_create(
    client: FoundryClient,
    attributes: str,
    name: str,
    organizations: str,
    description: typing.Optional[str],
):
    """
    Creates a new Group.
    """
    result = client.admin.Group.create(
        attributes=json.loads(attributes),
        name=name,
        organizations=json.loads(organizations),
        description=description,
    )
    click.echo(repr(result))


@admin_group.command("delete")
@click.argument("group_id", type=str, required=True)
@click.pass_obj
def admin_group_op_delete(
    client: FoundryClient,
    group_id: str,
):
    """
    Delete the Group with the specified id.
    """
    result = client.admin.Group.delete(
        group_id=group_id,
    )
    click.echo(repr(result))


@admin_group.command("get")
@click.argument("group_id", type=str, required=True)
@click.pass_obj
def admin_group_op_get(
    client: FoundryClient,
    group_id: str,
):
    """
    Get the Group with the specified id.
    """
    result = client.admin.Group.get(
        group_id=group_id,
    )
    click.echo(repr(result))


@admin_group.command("get_batch")
@click.argument("body", type=str, required=True)
@click.pass_obj
def admin_group_op_get_batch(
    client: FoundryClient,
    body: str,
):
    """
    Execute multiple get requests on Group.

    The maximum batch size for this endpoint is 500.
    """
    result = client.admin.Group.get_batch(
        body=json.loads(body),
    )
    click.echo(repr(result))


@admin_group.command("list")
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.pass_obj
def admin_group_op_list(
    client: FoundryClient,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    Lists all Groups.

    This is a paged endpoint. Each page may be smaller or larger than the requested page size. However, it is guaranteed that if there are more results available, the `nextPageToken` field will be populated. To get the next page, make the same request again, but set the value of the `pageToken` query parameter to be value of the `nextPageToken` value of the previous response. If there is no `nextPageToken` field in the response, you are on the last page.
    """
    result = client.admin.Group.list(
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@admin_group.command("list_current")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_group_op_list_current(
    client: FoundryClient,
    preview: typing.Optional[bool],
):
    """
    Returns all Groups which contain the current user as a direct or transitive member. For example if the current user is a member of Group A and Group A is a member of Group B, this endpoint will return Group A and Group B.

    Unlike the list Group Memberships endpoint which requires the `api:admin-read` scope, this endpoint
    does not require any particular scopes and can be used by any authenticated user to retrieve their own
    group memberships.

    """
    result = client.admin.Group.list_current(
        preview=preview,
    )
    click.echo(repr(result))


@admin_group.command("replace")
@click.argument("group_id", type=str, required=True)
@click.option(
    "--attributes",
    type=str,
    required=True,
    help="""A map of the Group's attributes. Attributes prefixed with "multipass:" are reserved for internal use by Foundry and are subject to change.""",
)
@click.option("--name", type=str, required=True, help="""The name of the Group.""")
@click.option(
    "--organizations",
    type=str,
    required=True,
    help="""The RIDs of the Organizations whose members can see this group. At least one Organization RID must be listed.
""",
)
@click.option("--description", type=str, required=False, help="""A description of the Group.""")
@click.pass_obj
def admin_group_op_replace(
    client: FoundryClient,
    group_id: str,
    attributes: str,
    name: str,
    organizations: str,
    description: typing.Optional[str],
):
    """
    When replacing groups, you must send all attributes that begin with `multipass:` exactly as they appear when calling the Get Group endpoint.
    """
    result = client.admin.Group.replace(
        group_id=group_id,
        attributes=json.loads(attributes),
        name=name,
        organizations=json.loads(organizations),
        description=description,
    )
    click.echo(repr(result))


@admin_group.command("search")
@click.option("--where", type=str, required=True, help="""""")
@click.option("--page_size", type=int, required=False, help="""""")
@click.option("--page_token", type=str, required=False, help="""""")
@click.pass_obj
def admin_group_op_search(
    client: FoundryClient,
    where: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    Perform a case-insensitive prefix search for groups based on group name.

    """
    result = client.admin.Group.search(
        where=json.loads(where),
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@admin_group.group("group_membership_expiration_policy")
def admin_group_group_membership_expiration_policy():
    pass


@admin_group_group_membership_expiration_policy.command("get")
@click.argument("group_id", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_group_group_membership_expiration_policy_op_get(
    client: FoundryClient,
    group_id: str,
    preview: typing.Optional[bool],
):
    """
    Get the GroupMembershipExpirationPolicy.
    """
    result = client.admin.Group.MembershipExpirationPolicy.get(
        group_id=group_id,
        preview=preview,
    )
    click.echo(repr(result))


@admin_group_group_membership_expiration_policy.command("replace")
@click.argument("group_id", type=str, required=True)
@click.option(
    "--maximum_duration",
    type=int,
    required=False,
    help="""Members in this group must be added with expirations that are less than this duration in seconds into the future from the time they are added.
""",
)
@click.option(
    "--maximum_value",
    type=click.DateTime(),
    required=False,
    help="""Members in this group must be added with expiration times that occur before this value.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_group_group_membership_expiration_policy_op_replace(
    client: FoundryClient,
    group_id: str,
    maximum_duration: typing.Optional[int],
    maximum_value: typing.Optional[datetime],
    preview: typing.Optional[bool],
):
    """
    Replace the GroupMembershipExpirationPolicy.
    """
    result = client.admin.Group.MembershipExpirationPolicy.replace(
        group_id=group_id,
        maximum_duration=maximum_duration,
        maximum_value=maximum_value,
        preview=preview,
    )
    click.echo(repr(result))


@admin_group.group("group_member")
def admin_group_group_member():
    pass


@admin_group_group_member.command("add")
@click.argument("group_id", type=str, required=True)
@click.option("--principal_ids", type=str, required=True, help="""""")
@click.option("--expiration", type=click.DateTime(), required=False, help="""""")
@click.pass_obj
def admin_group_group_member_op_add(
    client: FoundryClient,
    group_id: str,
    principal_ids: str,
    expiration: typing.Optional[datetime],
):
    """ """
    result = client.admin.Group.GroupMember.add(
        group_id=group_id,
        principal_ids=json.loads(principal_ids),
        expiration=expiration,
    )
    click.echo(repr(result))


@admin_group_group_member.command("list")
@click.argument("group_id", type=str, required=True)
@click.option(
    "--include_expirations",
    type=bool,
    required=False,
    help="""When true, includes the expiration time of any temporary members of this group. `includeExpirations` 
cannot be set to true if `transitive` is also set to true.

Defaults to false.
""",
)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.option(
    "--transitive",
    type=bool,
    required=False,
    help="""When true, includes the transitive members of groups contained within this group. For example, say the
Group has member Group A, and Group A has member User B. If `transitive=false` only Group A will
be returned, but if `transitive=true` then Group A and User B will be returned. This
will recursively resolve Groups through all layers of nesting.

If `transitive` is true, `includeExpirations` cannot also be set to true.

Defaults to false.
""",
)
@click.pass_obj
def admin_group_group_member_op_list(
    client: FoundryClient,
    group_id: str,
    include_expirations: typing.Optional[bool],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    transitive: typing.Optional[bool],
):
    """
    Lists all members (which can be a User or a Group) of a given Group.

    This is a paged endpoint. Each page may be smaller or larger than the requested page size. However,
    it is guaranteed that if there are more results available, the `nextPageToken` field will be populated.
    To get the next page, make the same request again, but set the value of the `pageToken` query parameter
    to be value of the `nextPageToken` value of the previous response. If there is no `nextPageToken` field
    in the response, you are on the last page.

    """
    result = client.admin.Group.GroupMember.list(
        group_id=group_id,
        include_expirations=include_expirations,
        page_size=page_size,
        page_token=page_token,
        transitive=transitive,
    )
    click.echo(repr(result))


@admin_group_group_member.command("remove")
@click.argument("group_id", type=str, required=True)
@click.option("--principal_ids", type=str, required=True, help="""""")
@click.pass_obj
def admin_group_group_member_op_remove(
    client: FoundryClient,
    group_id: str,
    principal_ids: str,
):
    """ """
    result = client.admin.Group.GroupMember.remove(
        group_id=group_id,
        principal_ids=json.loads(principal_ids),
    )
    click.echo(repr(result))


@admin_group.group("group_provider_info")
def admin_group_group_provider_info():
    pass


@admin_group_group_provider_info.command("get")
@click.argument("group_id", type=str, required=True)
@click.pass_obj
def admin_group_group_provider_info_op_get(
    client: FoundryClient,
    group_id: str,
):
    """
    Get the GroupProviderInfo.
    """
    result = client.admin.Group.ProviderInfo.get(
        group_id=group_id,
    )
    click.echo(repr(result))


@admin_group_group_provider_info.command("replace")
@click.argument("group_id", type=str, required=True)
@click.option(
    "--provider_id",
    type=str,
    required=True,
    help="""The ID of the Group in the external authentication provider. This value is determined by the authentication provider.
At most one Group can have a given provider ID in a given Realm.
""",
)
@click.pass_obj
def admin_group_group_provider_info_op_replace(
    client: FoundryClient,
    group_id: str,
    provider_id: str,
):
    """
    Replace the GroupProviderInfo.
    """
    result = client.admin.Group.ProviderInfo.replace(
        group_id=group_id,
        provider_id=provider_id,
    )
    click.echo(repr(result))


@admin.group("enrollment")
def admin_enrollment():
    pass


@admin_enrollment.command("get")
@click.argument("enrollment_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_enrollment_op_get(
    client: FoundryClient,
    enrollment_rid: str,
    preview: typing.Optional[bool],
):
    """
    Get the Enrollment with the specified rid.
    """
    result = client.admin.Enrollment.get(
        enrollment_rid=enrollment_rid,
        preview=preview,
    )
    click.echo(repr(result))


@admin_enrollment.command("get_current")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_enrollment_op_get_current(
    client: FoundryClient,
    preview: typing.Optional[bool],
):
    """
    Returns the Enrollment associated with the current User's primary organization.

    """
    result = client.admin.Enrollment.get_current(
        preview=preview,
    )
    click.echo(repr(result))


@admin_enrollment.group("authentication_provider")
def admin_enrollment_authentication_provider():
    pass


@admin_enrollment_authentication_provider.command("get")
@click.argument("enrollment_rid", type=str, required=True)
@click.argument("authentication_provider_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_enrollment_authentication_provider_op_get(
    client: FoundryClient,
    enrollment_rid: str,
    authentication_provider_rid: str,
    preview: typing.Optional[bool],
):
    """
    Get the AuthenticationProvider with the specified rid.
    """
    result = client.admin.Enrollment.AuthenticationProvider.get(
        enrollment_rid=enrollment_rid,
        authentication_provider_rid=authentication_provider_rid,
        preview=preview,
    )
    click.echo(repr(result))


@admin_enrollment_authentication_provider.command("list")
@click.argument("enrollment_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_enrollment_authentication_provider_op_list(
    client: FoundryClient,
    enrollment_rid: str,
    preview: typing.Optional[bool],
):
    """
    Lists all AuthenticationProviders.


    """
    result = client.admin.Enrollment.AuthenticationProvider.list(
        enrollment_rid=enrollment_rid,
        preview=preview,
    )
    click.echo(repr(result))


@admin_enrollment_authentication_provider.command("preregister_group")
@click.argument("enrollment_rid", type=str, required=True)
@click.argument("authentication_provider_rid", type=str, required=True)
@click.option("--name", type=str, required=True, help="""""")
@click.option(
    "--organizations",
    type=str,
    required=True,
    help="""The RIDs of the Organizations that can view this group.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_enrollment_authentication_provider_op_preregister_group(
    client: FoundryClient,
    enrollment_rid: str,
    authentication_provider_rid: str,
    name: str,
    organizations: str,
    preview: typing.Optional[bool],
):
    """
    Register a Group with a given name before any users with this group log in through this Authentication Provider.
    Preregistered groups can be used anywhere other groups are used in the platform.

    """
    result = client.admin.Enrollment.AuthenticationProvider.preregister_group(
        enrollment_rid=enrollment_rid,
        authentication_provider_rid=authentication_provider_rid,
        name=name,
        organizations=json.loads(organizations),
        preview=preview,
    )
    click.echo(repr(result))


@admin_enrollment_authentication_provider.command("preregister_user")
@click.argument("enrollment_rid", type=str, required=True)
@click.argument("authentication_provider_rid", type=str, required=True)
@click.option(
    "--organization",
    type=str,
    required=True,
    help="""The RID of the user's primary Organization. This may be changed when the user logs in for the first
time depending on any configured Organization assignment rules.
""",
)
@click.option(
    "--username",
    type=str,
    required=True,
    help="""The new user's username. This must match one of the provider's supported username patterns.""",
)
@click.option("--attributes", type=str, required=False, help="""""")
@click.option("--email", type=str, required=False, help="""""")
@click.option("--family_name", type=str, required=False, help="""""")
@click.option("--given_name", type=str, required=False, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_enrollment_authentication_provider_op_preregister_user(
    client: FoundryClient,
    enrollment_rid: str,
    authentication_provider_rid: str,
    organization: str,
    username: str,
    attributes: typing.Optional[str],
    email: typing.Optional[str],
    family_name: typing.Optional[str],
    given_name: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Register a User with a given username before they log in to the platform for the first time through this
    Authentication Provider. Preregistered users can be assigned to groups and roles prior to first login.

    """
    result = client.admin.Enrollment.AuthenticationProvider.preregister_user(
        enrollment_rid=enrollment_rid,
        authentication_provider_rid=authentication_provider_rid,
        organization=organization,
        username=username,
        attributes=None if attributes is None else json.loads(attributes),
        email=email,
        family_name=family_name,
        given_name=given_name,
        preview=preview,
    )
    click.echo(repr(result))


@admin_enrollment.group("host")
def admin_enrollment_host():
    pass


@admin_enrollment_host.command("list")
@click.argument("enrollment_rid", type=str, required=True)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_enrollment_host_op_list(
    client: FoundryClient,
    enrollment_rid: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Lists all Hosts.

    This is a paged endpoint. Each page may be smaller or larger than the requested page size. However, it is guaranteed that if there are more results available, the `nextPageToken` field will be populated. To get the next page, make the same request again, but set the value of the `pageToken` query parameter to be value of the `nextPageToken` value of the previous response. If there is no `nextPageToken` field in the response, you are on the last page.
    """
    result = client.admin.Enrollment.Host.list(
        enrollment_rid=enrollment_rid,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
    )
    click.echo(repr(result))


@admin_enrollment.group("enrollment_role_assignment")
def admin_enrollment_enrollment_role_assignment():
    pass


@admin_enrollment_enrollment_role_assignment.command("add")
@click.argument("enrollment_rid", type=str, required=True)
@click.option("--role_assignments", type=str, required=True, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_enrollment_enrollment_role_assignment_op_add(
    client: FoundryClient,
    enrollment_rid: str,
    role_assignments: str,
    preview: typing.Optional[bool],
):
    """
    Assign roles to principals for the given Enrollment. At most 100 role assignments can be added in a single request.

    """
    result = client.admin.Enrollment.EnrollmentRoleAssignment.add(
        enrollment_rid=enrollment_rid,
        role_assignments=json.loads(role_assignments),
        preview=preview,
    )
    click.echo(repr(result))


@admin_enrollment_enrollment_role_assignment.command("list")
@click.argument("enrollment_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_enrollment_enrollment_role_assignment_op_list(
    client: FoundryClient,
    enrollment_rid: str,
    preview: typing.Optional[bool],
):
    """
    List all principals who are assigned a role for the given Enrollment.

    """
    result = client.admin.Enrollment.EnrollmentRoleAssignment.list(
        enrollment_rid=enrollment_rid,
        preview=preview,
    )
    click.echo(repr(result))


@admin_enrollment_enrollment_role_assignment.command("remove")
@click.argument("enrollment_rid", type=str, required=True)
@click.option("--role_assignments", type=str, required=True, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_enrollment_enrollment_role_assignment_op_remove(
    client: FoundryClient,
    enrollment_rid: str,
    role_assignments: str,
    preview: typing.Optional[bool],
):
    """
    Remove roles from principals for the given Enrollment. At most 100 role assignments can be removed in a single request.

    """
    result = client.admin.Enrollment.EnrollmentRoleAssignment.remove(
        enrollment_rid=enrollment_rid,
        role_assignments=json.loads(role_assignments),
        preview=preview,
    )
    click.echo(repr(result))


@admin.group("cbac_marking_restrictions")
def admin_cbac_marking_restrictions():
    pass


@admin_cbac_marking_restrictions.command("get")
@click.option(
    "--marking_ids",
    type=str,
    required=False,
    help="""The marking IDs for which to get restrictions.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_cbac_marking_restrictions_op_get(
    client: FoundryClient,
    marking_ids: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Returns disallowed, implied, and required markings for the given set of marking IDs.
    """
    result = client.admin.CbacMarkingRestrictions.get(
        marking_ids=None if marking_ids is None else json.loads(marking_ids),
        preview=preview,
    )
    click.echo(repr(result))


@admin.group("cbac_banner")
def admin_cbac_banner():
    pass


@admin_cbac_banner.command("get")
@click.option(
    "--display_type",
    type=click.Choice(["BANNER_LINE", "PORTION_MARKING"]),
    required=False,
    help="""The display type of the banner. Defaults to `PORTION_MARKING`. `BANNER_LINE` is a long classification
string used in the header of a document; `PORTION_MARKING` is a short classification string used for
individual paragraphs.
""",
)
@click.option(
    "--marking_ids",
    type=str,
    required=False,
    help="""The marking IDs for which to generate a banner. Duplicate marking IDs are ignored. Marking IDs that
the current CBAC configuration does not recognize are ignored and omitted from the `markings` response.
""",
)
@click.pass_obj
def admin_cbac_banner_op_get(
    client: FoundryClient,
    display_type: typing.Optional[typing.Literal["BANNER_LINE", "PORTION_MARKING"]],
    marking_ids: typing.Optional[str],
):
    """
    Returns a classification banner string and colors for the given set of marking IDs.
    """
    result = client.admin.CbacBanner.get(
        display_type=display_type,
        marking_ids=None if marking_ids is None else json.loads(marking_ids),
    )
    click.echo(repr(result))


@admin_cbac_banner.command("get_for_resources")
@click.option(
    "--resource_rids",
    type=str,
    required=True,
    help="""Resource RIDs to include. The caller must have access to every resource.""",
)
@click.option(
    "--display_type",
    type=click.Choice(["BANNER_LINE", "PORTION_MARKING"]),
    required=False,
    help="""The display type of the banner. Defaults to PORTION_MARKING. BANNER_LINE is the long classification string used in the header of a document; PORTION_MARKING is a short classification string used for individual paragraphs""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def admin_cbac_banner_op_get_for_resources(
    client: FoundryClient,
    resource_rids: str,
    display_type: typing.Optional[typing.Literal["BANNER_LINE", "PORTION_MARKING"]],
    preview: typing.Optional[bool],
):
    """
    Returns a combined CBAC banner for the requested resources.
    """
    result = client.admin.CbacBanner.get_for_resources(
        resource_rids=json.loads(resource_rids),
        display_type=display_type,
        preview=preview,
    )
    click.echo(repr(result))


@cli.group("agents")
def agents():
    pass


@agents.group("agent_session")
def agents_agent_session():
    pass


@agents_agent_session.command("create")
@click.option("--agent", type=str, required=True, help="""""")
@click.option(
    "--agent_version",
    type=str,
    required=True,
    help="""The Agent version the session was created for.""",
)
@click.option(
    "--arguments",
    type=str,
    required=True,
    help="""Values for the creation arguments.

A missing key is treated as as `undefined`. A present key with an empty value is treated as `null`.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--scenario_rid",
    type=str,
    required=False,
    help="""The resource identifier of an ontology scenario to execute the Agent session in.
If omitted, no explicit scenario is used.
""",
)
@click.pass_obj
def agents_agent_session_op_create(
    client: FoundryClient,
    agent: str,
    agent_version: str,
    arguments: str,
    preview: typing.Optional[bool],
    scenario_rid: typing.Optional[str],
):
    """
    Create a session for the specified Agent version. Creating a session runs Agent logic and may modify
    platform data.

    """
    result = client.agents.AgentSession.create(
        agent=json.loads(agent),
        agent_version=agent_version,
        arguments=json.loads(arguments),
        preview=preview,
        scenario_rid=scenario_rid,
    )
    click.echo(repr(result))


@agents_agent_session.command("get")
@click.argument("agent_session_id", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def agents_agent_session_op_get(
    client: FoundryClient,
    agent_session_id: str,
    preview: typing.Optional[bool],
):
    """
    Get the metadata of an Agent session.
    """
    result = client.agents.AgentSession.get(
        agent_session_id=agent_session_id,
        preview=preview,
    )
    click.echo(repr(result))


@agents_agent_session.command("get_session_state")
@click.argument("agent_session_id", type=str, required=True)
@click.option(
    "--consistency_key",
    type=str,
    required=False,
    help="""The minimum session state the response must include. If the requested state is not yet available, the
result is `behind`. When omitted, the API returns the latest session state available to the server.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def agents_agent_session_op_get_session_state(
    client: FoundryClient,
    agent_session_id: str,
    consistency_key: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Get the state of an Agent session.
    """
    result = client.agents.AgentSession.get_session_state(
        agent_session_id=agent_session_id,
        consistency_key=consistency_key,
        preview=preview,
    )
    click.echo(repr(result))


@agents_agent_session.command("send_event")
@click.argument("agent_session_id", type=str, required=True)
@click.option("--event", type=str, required=True, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def agents_agent_session_op_send_event(
    client: FoundryClient,
    agent_session_id: str,
    event: str,
    preview: typing.Optional[bool],
):
    """
    Send an event to the specified Agent session. Handling an event runs Agent logic and may modify platform data. An
    `accepted` result confirms that the event was accepted for handling. Retry a `sessionNotReady` result after a short delay.

    """
    result = client.agents.AgentSession.send_event(
        agent_session_id=agent_session_id,
        event=json.loads(event),
        preview=preview,
    )
    click.echo(repr(result))


@agents.group("agent_definition")
def agents_agent_definition():
    pass


@agents_agent_definition.group("agent_definition_version")
def agents_agent_definition_agent_definition_version():
    pass


@agents_agent_definition_agent_definition_version.command("get")
@click.argument("agent_definition_api_name", type=str, required=True)
@click.argument("agent_definition_version_version", type=str, required=True)
@click.option("--ontology", type=str, required=True, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def agents_agent_definition_agent_definition_version_op_get(
    client: FoundryClient,
    agent_definition_api_name: str,
    agent_definition_version_version: str,
    ontology: str,
    preview: typing.Optional[bool],
):
    """
    Get the AgentDefinitionVersion with the specified version.
    """
    result = client.agents.AgentDefinition.Version.get(
        agent_definition_api_name=agent_definition_api_name,
        agent_definition_version_version=agent_definition_version_version,
        ontology=ontology,
        preview=preview,
    )
    click.echo(repr(result))


@cli.group("aip_agents")
def aip_agents():
    pass


@aip_agents.group("agent")
def aip_agents_agent():
    pass


@aip_agents_agent.command("all_sessions")
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""The maximum number of sessions to return in a single page. The maximum allowed value is 100.
Defaults to 100 if not specified.
""",
)
@click.option("--page_token", type=str, required=False, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def aip_agents_agent_op_all_sessions(
    client: FoundryClient,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    List all conversation sessions between the calling user and all accessible Chatbot Studio Agents that were created by this client.
    Sessions are returned in order of most recently updated first.

    """
    result = client.aip_agents.Agent.all_sessions(
        page_size=page_size,
        page_token=page_token,
        preview=preview,
    )
    click.echo(repr(result))


@aip_agents_agent.command("get")
@click.argument("agent_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--version",
    type=str,
    required=False,
    help="""The version of the Chatbot Studio Agent to retrieve. If not specified, the latest published version will be returned.
""",
)
@click.pass_obj
def aip_agents_agent_op_get(
    client: FoundryClient,
    agent_rid: str,
    preview: typing.Optional[bool],
    version: typing.Optional[str],
):
    """
    Get details for a Chatbot Studio Agent.
    """
    result = client.aip_agents.Agent.get(
        agent_rid=agent_rid,
        preview=preview,
        version=version,
    )
    click.echo(repr(result))


@aip_agents_agent.group("session")
def aip_agents_agent_session():
    pass


@aip_agents_agent_session.command("blocking_continue")
@click.argument("agent_rid", type=str, required=True)
@click.argument("session_rid", type=str, required=True)
@click.option(
    "--parameter_inputs",
    type=str,
    required=True,
    help="""Any supplied values for [application variables](https://palantir.com/docs/foundry/chatbot-studio/application-state/) to pass to the Chatbot Studio Agent for the exchange.
""",
)
@click.option(
    "--user_input",
    type=str,
    required=True,
    help="""The user message for the Chatbot Studio Agent to respond to.""",
)
@click.option(
    "--contexts_override",
    type=str,
    required=False,
    help="""If set, automatic [context retrieval](https://palantir.com/docs/foundry/chatbot-studio/retrieval-context/) is skipped and the list of specified context is provided to the Chatbot Studio Agent instead.
If omitted, relevant context for the user message is automatically retrieved and included in the prompt, based on data sources configured on the Chatbot Studio Agent for the session.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--session_trace_id",
    type=str,
    required=False,
    help="""The unique identifier to use for this continue session trace. By generating and passing this ID to the
`blockingContinue` endpoint, clients can use this trace ID to separately load details of the trace used
to generate a result, while the result is in progress. If omitted, it will be generated automatically.
Clients can check the generated ID by inspecting the `sessionTraceId` in the `SessionExchangeResult`.
""",
)
@click.pass_obj
def aip_agents_agent_session_op_blocking_continue(
    client: FoundryClient,
    agent_rid: str,
    session_rid: str,
    parameter_inputs: str,
    user_input: str,
    contexts_override: typing.Optional[str],
    preview: typing.Optional[bool],
    session_trace_id: typing.Optional[str],
):
    """
    Continue a conversation session with a Chatbot Studio Agent, or add the first exchange to a session after creation.
    Adds a new exchange to the session with the provided inputs, and generates a response from the Chatbot Studio Agent.
    Blocks on returning the result of the added exchange until the response is fully generated.
    Streamed responses are also supported; see `streamingContinue` for details.
    Concurrent requests to continue the same session are not supported.
    Clients should wait to receive a response before sending the next message.

    """
    result = client.aip_agents.Agent.Session.blocking_continue(
        agent_rid=agent_rid,
        session_rid=session_rid,
        parameter_inputs=json.loads(parameter_inputs),
        user_input=json.loads(user_input),
        contexts_override=None if contexts_override is None else json.loads(contexts_override),
        preview=preview,
        session_trace_id=session_trace_id,
    )
    click.echo(repr(result))


@aip_agents_agent_session.command("cancel")
@click.argument("agent_rid", type=str, required=True)
@click.argument("session_rid", type=str, required=True)
@click.option(
    "--message_id",
    type=str,
    required=True,
    help="""The identifier for the in-progress exchange to cancel.
This should match the `messageId` which was provided when initiating the exchange with `streamingContinue`.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--response",
    type=str,
    required=False,
    help="""When specified, the exchange is added to the session with the client-provided response as the result.
When omitted, the exchange is not added to the session.
""",
)
@click.pass_obj
def aip_agents_agent_session_op_cancel(
    client: FoundryClient,
    agent_rid: str,
    session_rid: str,
    message_id: str,
    preview: typing.Optional[bool],
    response: typing.Optional[str],
):
    """
    Cancel an in-progress streamed exchange with a Chatbot Studio Agent which was initiated with `streamingContinue`.
    Canceling an exchange allows clients to prevent the exchange from being added to the session, or to provide a response to replace the Chatbot Studio Agent-generated response.
    Note that canceling an exchange does not terminate the stream returned by `streamingContinue`; clients should close the stream on triggering the cancellation request to stop reading from the stream.

    """
    result = client.aip_agents.Agent.Session.cancel(
        agent_rid=agent_rid,
        session_rid=session_rid,
        message_id=message_id,
        preview=preview,
        response=response,
    )
    click.echo(repr(result))


@aip_agents_agent_session.command("create")
@click.argument("agent_rid", type=str, required=True)
@click.option(
    "--agent_version",
    type=str,
    required=False,
    help="""The version of the Chatbot Studio Agent associated with the session.
This can be set by clients on session creation.
If not specified, defaults to use the latest published version of the Chatbot Studio Agent at session creation time.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def aip_agents_agent_session_op_create(
    client: FoundryClient,
    agent_rid: str,
    agent_version: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Create a new conversation session between the calling user and a Chatbot Studio Agent.
    Use `blockingContinue` or `streamingContinue` to start adding exchanges to the session.

    """
    result = client.aip_agents.Agent.Session.create(
        agent_rid=agent_rid,
        agent_version=agent_version,
        preview=preview,
    )
    click.echo(repr(result))


@aip_agents_agent_session.command("delete")
@click.argument("agent_rid", type=str, required=True)
@click.argument("session_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def aip_agents_agent_session_op_delete(
    client: FoundryClient,
    agent_rid: str,
    session_rid: str,
    preview: typing.Optional[bool],
):
    """
    Delete a conversation session between the calling user and a Chatbot Studio Agent.
    Once deleted, the session can no longer be accessed and will not appear in session lists.

    """
    result = client.aip_agents.Agent.Session.delete(
        agent_rid=agent_rid,
        session_rid=session_rid,
        preview=preview,
    )
    click.echo(repr(result))


@aip_agents_agent_session.command("get")
@click.argument("agent_rid", type=str, required=True)
@click.argument("session_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def aip_agents_agent_session_op_get(
    client: FoundryClient,
    agent_rid: str,
    session_rid: str,
    preview: typing.Optional[bool],
):
    """
    Get the details of a conversation session between the calling user and a Chatbot Studio Agent.
    """
    result = client.aip_agents.Agent.Session.get(
        agent_rid=agent_rid,
        session_rid=session_rid,
        preview=preview,
    )
    click.echo(repr(result))


@aip_agents_agent_session.command("list")
@click.argument("agent_rid", type=str, required=True)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def aip_agents_agent_session_op_list(
    client: FoundryClient,
    agent_rid: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    List all conversation sessions between the calling user and a Chatbot Studio Agent that was created by this client.
    This does not list sessions for the user created by other clients.
    For example, any sessions created by the user in AIP Chatbot Studio will not be listed here.
    Sessions are returned in order of most recently updated first.

    """
    result = client.aip_agents.Agent.Session.list(
        agent_rid=agent_rid,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
    )
    click.echo(repr(result))


@aip_agents_agent_session.command("rag_context")
@click.argument("agent_rid", type=str, required=True)
@click.argument("session_rid", type=str, required=True)
@click.option(
    "--parameter_inputs",
    type=str,
    required=True,
    help="""Any values for [application variables](https://palantir.com/docs/foundry/chatbot-studio/application-state/) to use for the context retrieval.
""",
)
@click.option(
    "--user_input",
    type=str,
    required=True,
    help="""The user message to retrieve relevant context for from the configured Chatbot Studio Agent data sources.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def aip_agents_agent_session_op_rag_context(
    client: FoundryClient,
    agent_rid: str,
    session_rid: str,
    parameter_inputs: str,
    user_input: str,
    preview: typing.Optional[bool],
):
    """
    Retrieve relevant [context](https://palantir.com/docs/foundry/chatbot-studio/core-concepts/#retrieval-context) for a user message from the data sources configured for the session.
    This allows clients to pre-retrieve context for a user message before sending it to the Chatbot Studio Agent with the `contextsOverride` option when continuing a session, to allow any pre-processing of the context before sending it to the Chatbot Studio Agent.

    """
    result = client.aip_agents.Agent.Session.rag_context(
        agent_rid=agent_rid,
        session_rid=session_rid,
        parameter_inputs=json.loads(parameter_inputs),
        user_input=json.loads(user_input),
        preview=preview,
    )
    click.echo(repr(result))


@aip_agents_agent_session.command("streaming_continue")
@click.argument("agent_rid", type=str, required=True)
@click.argument("session_rid", type=str, required=True)
@click.option(
    "--parameter_inputs",
    type=str,
    required=True,
    help="""Any supplied values for [application variables](https://palantir.com/docs/foundry/chatbot-studio/application-state/) to pass to the Chatbot Studio Agent for the exchange.
""",
)
@click.option(
    "--user_input",
    type=str,
    required=True,
    help="""The user message for the Chatbot Studio Agent to respond to.""",
)
@click.option(
    "--contexts_override",
    type=str,
    required=False,
    help="""If set, automatic [context](https://palantir.com/docs/foundry/chatbot-studio/retrieval-context/) retrieval is skipped and the list of specified context is provided to the Chatbot Studio Agent instead.
If omitted, relevant context for the user message is automatically retrieved and included in the prompt, based on data sources configured on the Chatbot Studio Agent for the session.
""",
)
@click.option(
    "--message_id",
    type=str,
    required=False,
    help="""A client-generated Universally Unique Identifier (UUID) to identify the message, which the client can use to cancel the exchange before the streaming response is complete.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--session_trace_id",
    type=str,
    required=False,
    help="""The unique identifier to use for this continue session trace. By generating and passing this ID to the
`streamingContinue` endpoint, clients can use this trace ID to separately load details of the trace used
to generate a result, while the result is in progress. If omitted, it will be generated automatically.
Clients can check the generated ID by inspecting the `sessionTraceId` in the `SessionExchangeResult`,
which can be loaded via the `getContent` endpoint.
""",
)
@click.pass_obj
def aip_agents_agent_session_op_streaming_continue(
    client: FoundryClient,
    agent_rid: str,
    session_rid: str,
    parameter_inputs: str,
    user_input: str,
    contexts_override: typing.Optional[str],
    message_id: typing.Optional[str],
    preview: typing.Optional[bool],
    session_trace_id: typing.Optional[str],
):
    """
    Continue a conversation session with a Chatbot Studio Agent, or add the first exchange to a session after creation.
    Adds a new exchange to the session with the provided inputs, and generates a response from the Chatbot Studio Agent.
    Returns a stream of the Chatbot Studio Agent response text (formatted using markdown) for clients to consume as the response is generated.
    On completion of the streamed response, clients can load the full details of the exchange that was added to the session by reloading the session content.
    Streamed exchanges also support cancellation; see `cancel` for details.
    Concurrent requests to continue the same session are not supported.
    Clients should wait to receive a response, or cancel the in-progress exchange, before sending the next message.

    """
    result = client.aip_agents.Agent.Session.streaming_continue(
        agent_rid=agent_rid,
        session_rid=session_rid,
        parameter_inputs=json.loads(parameter_inputs),
        user_input=json.loads(user_input),
        contexts_override=None if contexts_override is None else json.loads(contexts_override),
        message_id=message_id,
        preview=preview,
        session_trace_id=session_trace_id,
    )
    click.echo(result)


@aip_agents_agent_session.command("update_title")
@click.argument("agent_rid", type=str, required=True)
@click.argument("session_rid", type=str, required=True)
@click.option(
    "--title",
    type=str,
    required=True,
    help="""The new title for the session.
The maximum title length is 200 characters. Titles are truncated if they exceed this length.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def aip_agents_agent_session_op_update_title(
    client: FoundryClient,
    agent_rid: str,
    session_rid: str,
    title: str,
    preview: typing.Optional[bool],
):
    """
    Update the title for a session.
    Use this to set a custom title for a session to help identify it in the list of sessions with a Chatbot Studio Agent.

    """
    result = client.aip_agents.Agent.Session.update_title(
        agent_rid=agent_rid,
        session_rid=session_rid,
        title=title,
        preview=preview,
    )
    click.echo(repr(result))


@aip_agents_agent_session.group("session_trace")
def aip_agents_agent_session_session_trace():
    pass


@aip_agents_agent_session_session_trace.command("get")
@click.argument("agent_rid", type=str, required=True)
@click.argument("session_rid", type=str, required=True)
@click.argument("session_trace_id", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def aip_agents_agent_session_session_trace_op_get(
    client: FoundryClient,
    agent_rid: str,
    session_rid: str,
    session_trace_id: str,
    preview: typing.Optional[bool],
):
    """
    Get the trace of a Chatbot Studio Agent response. The trace lists the sequence of steps that a Chatbot Studio Agent took to arrive at
    an answer. For example, a trace may include steps such as context retrieval and tool calls. Clients should
    poll this endpoint to check the realtime progress of a response until the trace is completed.

    """
    result = client.aip_agents.Agent.Session.SessionTrace.get(
        agent_rid=agent_rid,
        session_rid=session_rid,
        session_trace_id=session_trace_id,
        preview=preview,
    )
    click.echo(repr(result))


@aip_agents_agent_session.group("content")
def aip_agents_agent_session_content():
    pass


@aip_agents_agent_session_content.command("get")
@click.argument("agent_rid", type=str, required=True)
@click.argument("session_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def aip_agents_agent_session_content_op_get(
    client: FoundryClient,
    agent_rid: str,
    session_rid: str,
    preview: typing.Optional[bool],
):
    """
    Get the conversation content for a session between the calling user and a Chatbot Studio Agent.
    """
    result = client.aip_agents.Agent.Session.Content.get(
        agent_rid=agent_rid,
        session_rid=session_rid,
        preview=preview,
    )
    click.echo(repr(result))


@aip_agents_agent.group("agent_version")
def aip_agents_agent_agent_version():
    pass


@aip_agents_agent_agent_version.command("get")
@click.argument("agent_rid", type=str, required=True)
@click.argument("agent_version_string", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def aip_agents_agent_agent_version_op_get(
    client: FoundryClient,
    agent_rid: str,
    agent_version_string: str,
    preview: typing.Optional[bool],
):
    """
    Get version details for a Chatbot Studio Agent.
    """
    result = client.aip_agents.Agent.AgentVersion.get(
        agent_rid=agent_rid,
        agent_version_string=agent_version_string,
        preview=preview,
    )
    click.echo(repr(result))


@aip_agents_agent_agent_version.command("list")
@click.argument("agent_rid", type=str, required=True)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def aip_agents_agent_agent_version_op_list(
    client: FoundryClient,
    agent_rid: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    List all versions for a Chatbot Studio Agent.
    Versions are returned in descending order, by most recent versions first.

    """
    result = client.aip_agents.Agent.AgentVersion.list(
        agent_rid=agent_rid,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
    )
    click.echo(repr(result))


@cli.group("audit")
def audit():
    pass


@audit.group("organization")
def audit_organization():
    pass


@audit_organization.group("log_file")
def audit_organization_log_file():
    pass


@audit_organization_log_file.command("content")
@click.argument("organization_rid", type=str, required=True)
@click.argument("log_file_id", type=str, required=True)
@click.pass_obj
def audit_organization_log_file_op_content(
    client: FoundryClient,
    organization_rid: str,
    log_file_id: str,
):
    """ """
    result = client.audit.Organization.LogFile.content(
        organization_rid=organization_rid,
        log_file_id=log_file_id,
    )
    click.echo(result)


@audit_organization_log_file.command("list")
@click.argument("organization_rid", type=str, required=True)
@click.option(
    "--end_date",
    type=str,
    required=False,
    help="""List log files for audit events up until this date (inclusive). If absent, defaults to no end date. Use the returned `nextPageToken` to continually poll the  `listLogFiles` endpoint to list the latest available logs.
""",
)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.option(
    "--start_date",
    type=str,
    required=False,
    help="""List log files for audit events starting from this date. This parameter is required for the initial request (when `pageToken` is not provided).
""",
)
@click.pass_obj
def audit_organization_log_file_op_list(
    client: FoundryClient,
    organization_rid: str,
    end_date: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    start_date: typing.Optional[str],
):
    """
    Lists all LogFiles.

    This is a paged endpoint. Each page may be smaller or larger than the requested page size. However, it is guaranteed that if there are more results available, the `nextPageToken` field will be populated. To get the next page, make the same request again, but set the value of the `pageToken` query parameter to be value of the `nextPageToken` value of the previous response. If there is no `nextPageToken` field in the response, you are on the last page.
    """
    result = client.audit.Organization.LogFile.list(
        organization_rid=organization_rid,
        end_date=None if end_date is None else Date.fromisoformat(end_date),
        page_size=page_size,
        page_token=page_token,
        start_date=None if start_date is None else Date.fromisoformat(start_date),
    )
    click.echo(repr(result))


@cli.group("checkpoints")
def checkpoints():
    pass


@checkpoints.group("record")
def checkpoints_record():
    pass


@checkpoints_record.command("get")
@click.argument("record_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def checkpoints_record_op_get(
    client: FoundryClient,
    record_rid: str,
    preview: typing.Optional[bool],
):
    """
    Retrieve a single checkpoint record by id.
    """
    result = client.checkpoints.Record.get(
        record_rid=record_rid,
        preview=preview,
    )
    click.echo(repr(result))


@checkpoints_record.command("get_batch")
@click.argument("body", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def checkpoints_record_op_get_batch(
    client: FoundryClient,
    body: str,
    preview: typing.Optional[bool],
):
    """
    Fetch multiple checkpoint records in a single request. Records not found
    or inaccessible to the user will be omitted from the response.


    The maximum batch size for this endpoint is 100.
    """
    result = client.checkpoints.Record.get_batch(
        body=json.loads(body),
        preview=preview,
    )
    click.echo(repr(result))


@checkpoints_record.command("search")
@click.option("--where", type=str, required=True, help="""""")
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""The page size for the search request. If no value is provided, a default of `100` will be used.
""",
)
@click.option("--page_token", type=str, required=False, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--sort_direction",
    type=click.Choice(["ASC", "DESC"]),
    required=False,
    help="""Chronological order of creation time for records to be returned in. Defaults to reverse chronological order (DESC).
""",
)
@click.pass_obj
def checkpoints_record_op_search(
    client: FoundryClient,
    where: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
    sort_direction: typing.Optional[typing.Literal["ASC", "DESC"]],
):
    """
    Search for checkpoint records.
    """
    result = client.checkpoints.Record.search(
        where=json.loads(where),
        page_size=page_size,
        page_token=page_token,
        preview=preview,
        sort_direction=sort_direction,
    )
    click.echo(repr(result))


@cli.group("comments")
def comments():
    pass


@comments.group("comment")
def comments_comment():
    pass


@comments_comment.command("search")
@click.option(
    "--resource_rid",
    type=str,
    required=True,
    help="""The RID of the Foundry resource to retrieve comments for (objects, datasets, etc.).""",
)
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""The number of comments to return per page. Defaults to 100, with a maximum of 1000.
""",
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""Token for retrieving the next page of results from a previous request.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--sort_order",
    type=click.Choice(["OLDEST_TO_NEWEST", "NEWEST_TO_OLDEST"]),
    required=False,
    help="""The order to sort comments. Defaults to NEWEST_TO_OLDEST.""",
)
@click.pass_obj
def comments_comment_op_search(
    client: FoundryClient,
    resource_rid: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
    sort_order: typing.Optional[typing.Literal["OLDEST_TO_NEWEST", "NEWEST_TO_OLDEST"]],
):
    """
    Search for comments on a specific Foundry resource identified by its RID. Supports any resource type
    (objects, datasets, etc.). Includes pagination and configurable sort order.

    """
    result = client.comments.Comment.search(
        resource_rid=resource_rid,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
        sort_order=sort_order,
    )
    click.echo(repr(result))


@cli.group("connectivity")
def connectivity():
    pass


@connectivity.group("connection")
def connectivity_connection():
    pass


@connectivity_connection.command("create")
@click.option("--configuration", type=str, required=True, help="""""")
@click.option(
    "--display_name",
    type=str,
    required=True,
    help="""The display name of the Connection. The display name must not be blank.""",
)
@click.option("--parent_folder_rid", type=str, required=True, help="""""")
@click.option("--worker", type=str, required=True, help="""""")
@click.pass_obj
def connectivity_connection_op_create(
    client: FoundryClient,
    configuration: str,
    display_name: str,
    parent_folder_rid: str,
    worker: str,
):
    """
    Creates a new Connection with a [direct connection](https://palantir.com/docs/foundry/data-connection/core-concepts/#direct-connection) runtime.

    Any secrets specified in the request body are transmitted over the network encrypted using TLS. Once the
    secrets reach Foundry's servers, they will be temporarily decrypted and remain in plaintext in memory to
    be processed as needed. They will stay in plaintext in memory until the garbage collection process cleans
    up the memory. The secrets are always stored encrypted on our servers.
    By using this endpoint, you acknowledge and accept any potential risks associated with the temporary
    in-memory handling of secrets. If you do not want your secrets to be temporarily decrypted, you should
    use the Foundry UI instead.

    """
    result = client.connectivity.Connection.create(
        configuration=json.loads(configuration),
        display_name=display_name,
        parent_folder_rid=parent_folder_rid,
        worker=json.loads(worker),
    )
    click.echo(repr(result))


@connectivity_connection.command("get")
@click.argument("connection_rid", type=str, required=True)
@click.pass_obj
def connectivity_connection_op_get(
    client: FoundryClient,
    connection_rid: str,
):
    """
    Get the Connection with the specified rid.
    """
    result = client.connectivity.Connection.get(
        connection_rid=connection_rid,
    )
    click.echo(repr(result))


@connectivity_connection.command("get_configuration")
@click.argument("connection_rid", type=str, required=True)
@click.pass_obj
def connectivity_connection_op_get_configuration(
    client: FoundryClient,
    connection_rid: str,
):
    """
    Retrieves the ConnectionConfiguration of the [Connection](https://palantir.com/docs/foundry/data-connection/set-up-source/) itself.
    This operation is intended for use when other Connection data is not required, providing a lighter-weight alternative to `getConnection` operation.

    """
    result = client.connectivity.Connection.get_configuration(
        connection_rid=connection_rid,
    )
    click.echo(repr(result))


@connectivity_connection.command("get_configuration_batch")
@click.argument("body", type=str, required=True)
@click.pass_obj
def connectivity_connection_op_get_configuration_batch(
    client: FoundryClient,
    body: str,
):
    """
    Returns a map of Connection RIDs to their corresponding configurations.
    Connections are filtered from the response if they don't exist or the requesting token lacks the required permissions.


    The maximum batch size for this endpoint is 200.
    """
    result = client.connectivity.Connection.get_configuration_batch(
        body=json.loads(body),
    )
    click.echo(repr(result))


@connectivity_connection.command("update_export_settings")
@click.argument("connection_rid", type=str, required=True)
@click.option("--export_settings", type=str, required=True, help="""""")
@click.pass_obj
def connectivity_connection_op_update_export_settings(
    client: FoundryClient,
    connection_rid: str,
    export_settings: str,
):
    """
    Updates the [export settings on the Connection.](https://palantir.com/docs/foundry/data-connection/export-overview/#enable-exports-for-source)
    Only users with Information Security Officer role can modify the export settings.

    """
    result = client.connectivity.Connection.update_export_settings(
        connection_rid=connection_rid,
        export_settings=json.loads(export_settings),
    )
    click.echo(repr(result))


@connectivity_connection.command("update_secrets")
@click.argument("connection_rid", type=str, required=True)
@click.option(
    "--secrets",
    type=str,
    required=True,
    help="""The secrets to be updated. The specified secret names must already be configured on the connection.
""",
)
@click.pass_obj
def connectivity_connection_op_update_secrets(
    client: FoundryClient,
    connection_rid: str,
    secrets: str,
):
    """
    Updates the secrets on the connection to the specified secret values.
    Secrets that are currently configured on the connection but are omitted in the request will remain unchanged.

    Secrets are transmitted over the network encrypted using TLS. Once the secrets reach Foundry's servers,
    they will be temporarily decrypted and remain in plaintext in memory to be processed as needed.
    They will stay in plaintext in memory until the garbage collection process cleans up the memory.
    The secrets are always stored encrypted on our servers.

    By using this endpoint, you acknowledge and accept any potential risks associated with the temporary
    in-memory handling of secrets. If you do not want your secrets to be temporarily decrypted, you should
    use the Foundry UI instead.

    """
    result = client.connectivity.Connection.update_secrets(
        connection_rid=connection_rid,
        secrets=json.loads(secrets),
    )
    click.echo(repr(result))


@connectivity_connection.command("upload_custom_jdbc_drivers")
@click.argument("connection_rid", type=str, required=True)
@click.argument("body", type=click.File("rb"), required=True)
@click.option(
    "--file_name",
    type=str,
    required=True,
    help="""The file name of the uploaded JDBC driver. Must end with .jar
""",
)
@click.pass_obj
def connectivity_connection_op_upload_custom_jdbc_drivers(
    client: FoundryClient,
    connection_rid: str,
    body: io.BufferedReader,
    file_name: str,
):
    """
    Upload custom jdbc drivers to an existing JDBC connection.
    The body of the request must contain the binary content of the file and the `Content-Type` header must be `application/octet-stream`.

    """
    result = client.connectivity.Connection.upload_custom_jdbc_drivers(
        connection_rid=connection_rid,
        body=body.read(),
        file_name=file_name,
    )
    click.echo(repr(result))


@connectivity_connection.group("virtual_table")
def connectivity_connection_virtual_table():
    pass


@connectivity_connection_virtual_table.command("create")
@click.argument("connection_rid", type=str, required=True)
@click.option("--config", type=str, required=True, help="""""")
@click.option("--name", type=str, required=True, help="""""")
@click.option("--parent_rid", type=str, required=True, help="""""")
@click.option("--markings", type=str, required=False, help="""""")
@click.pass_obj
def connectivity_connection_virtual_table_op_create(
    client: FoundryClient,
    connection_rid: str,
    config: str,
    name: str,
    parent_rid: str,
    markings: typing.Optional[str],
):
    """
    Creates a new [Virtual Table](https://palantir.com/docs/foundry/data-integration/virtual-tables/) from an upstream table. The VirtualTable will be created
    in the specified parent folder and can be queried through Foundry's data access APIs.

    """
    result = client.connectivity.Connection.VirtualTable.create(
        connection_rid=connection_rid,
        config=json.loads(config),
        name=name,
        parent_rid=parent_rid,
        markings=None if markings is None else json.loads(markings),
    )
    click.echo(repr(result))


@connectivity_connection.group("table_import")
def connectivity_connection_table_import():
    pass


@connectivity_connection_table_import.command("create")
@click.argument("connection_rid", type=str, required=True)
@click.option("--config", type=str, required=True, help="""""")
@click.option(
    "--dataset_rid",
    type=str,
    required=True,
    help="""The RID of the output dataset. Can not be modified after the table import is created.""",
)
@click.option("--display_name", type=str, required=True, help="""""")
@click.option(
    "--import_mode", type=click.Choice(["SNAPSHOT", "APPEND"]), required=True, help=""""""
)
@click.option(
    "--allow_schema_changes",
    type=bool,
    required=False,
    help="""Allow the TableImport to succeed if the schema of imported rows does not match the existing dataset's schema. Defaults to false for new table imports.""",
)
@click.option(
    "--branch_name",
    type=str,
    required=False,
    help="""The branch name in the output dataset that will contain the imported data. Defaults to `master` for most enrollments. Can not be modified after the table import is created.""",
)
@click.pass_obj
def connectivity_connection_table_import_op_create(
    client: FoundryClient,
    connection_rid: str,
    config: str,
    dataset_rid: str,
    display_name: str,
    import_mode: typing.Literal["SNAPSHOT", "APPEND"],
    allow_schema_changes: typing.Optional[bool],
    branch_name: typing.Optional[str],
):
    """
    Creates a new TableImport.
    """
    result = client.connectivity.Connection.TableImport.create(
        connection_rid=connection_rid,
        config=json.loads(config),
        dataset_rid=dataset_rid,
        display_name=display_name,
        import_mode=import_mode,
        allow_schema_changes=allow_schema_changes,
        branch_name=branch_name,
    )
    click.echo(repr(result))


@connectivity_connection_table_import.command("delete")
@click.argument("connection_rid", type=str, required=True)
@click.argument("table_import_rid", type=str, required=True)
@click.pass_obj
def connectivity_connection_table_import_op_delete(
    client: FoundryClient,
    connection_rid: str,
    table_import_rid: str,
):
    """
    Delete the TableImport with the specified RID.
    Deleting the table import does not delete the destination dataset but the dataset will no longer
    be updated by this import.

    """
    result = client.connectivity.Connection.TableImport.delete(
        connection_rid=connection_rid,
        table_import_rid=table_import_rid,
    )
    click.echo(repr(result))


@connectivity_connection_table_import.command("execute")
@click.argument("connection_rid", type=str, required=True)
@click.argument("table_import_rid", type=str, required=True)
@click.pass_obj
def connectivity_connection_table_import_op_execute(
    client: FoundryClient,
    connection_rid: str,
    table_import_rid: str,
):
    """
    Executes the TableImport, which runs asynchronously as a [Foundry Build](https://palantir.com/docs/foundry/data-integration/builds/).
    The returned BuildRid can be used to check the status via the Orchestration API.

    """
    result = client.connectivity.Connection.TableImport.execute(
        connection_rid=connection_rid,
        table_import_rid=table_import_rid,
    )
    click.echo(repr(result))


@connectivity_connection_table_import.command("get")
@click.argument("connection_rid", type=str, required=True)
@click.argument("table_import_rid", type=str, required=True)
@click.pass_obj
def connectivity_connection_table_import_op_get(
    client: FoundryClient,
    connection_rid: str,
    table_import_rid: str,
):
    """
    Get the TableImport with the specified rid.
    """
    result = client.connectivity.Connection.TableImport.get(
        connection_rid=connection_rid,
        table_import_rid=table_import_rid,
    )
    click.echo(repr(result))


@connectivity_connection_table_import.command("list")
@click.argument("connection_rid", type=str, required=True)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.pass_obj
def connectivity_connection_table_import_op_list(
    client: FoundryClient,
    connection_rid: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    Lists all table imports defined for this connection.
    Only table imports that the user has permissions to view will be returned.

    """
    result = client.connectivity.Connection.TableImport.list(
        connection_rid=connection_rid,
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@connectivity_connection_table_import.command("replace")
@click.argument("connection_rid", type=str, required=True)
@click.argument("table_import_rid", type=str, required=True)
@click.option("--config", type=str, required=True, help="""""")
@click.option("--display_name", type=str, required=True, help="""""")
@click.option(
    "--import_mode", type=click.Choice(["SNAPSHOT", "APPEND"]), required=True, help=""""""
)
@click.option(
    "--allow_schema_changes",
    type=bool,
    required=False,
    help="""Allow the TableImport to succeed if the schema of imported rows does not match the existing dataset's schema. Defaults to false for new table imports.""",
)
@click.pass_obj
def connectivity_connection_table_import_op_replace(
    client: FoundryClient,
    connection_rid: str,
    table_import_rid: str,
    config: str,
    display_name: str,
    import_mode: typing.Literal["SNAPSHOT", "APPEND"],
    allow_schema_changes: typing.Optional[bool],
):
    """
    Replace the TableImport with the specified rid.
    """
    result = client.connectivity.Connection.TableImport.replace(
        connection_rid=connection_rid,
        table_import_rid=table_import_rid,
        config=json.loads(config),
        display_name=display_name,
        import_mode=import_mode,
        allow_schema_changes=allow_schema_changes,
    )
    click.echo(repr(result))


@connectivity_connection.group("file_import")
def connectivity_connection_file_import():
    pass


@connectivity_connection_file_import.command("create")
@click.argument("connection_rid", type=str, required=True)
@click.option(
    "--dataset_rid",
    type=str,
    required=True,
    help="""The RID of the output dataset. Can not be modified after the file import is created.""",
)
@click.option("--display_name", type=str, required=True, help="""""")
@click.option(
    "--file_import_filters",
    type=str,
    required=True,
    help="""Use filters to limit which files should be imported. Filters are applied in the order they are defined. A different ordering of filters may lead to a more optimized import. [Learn more about optimizing file imports.](https://palantir.com/docs/foundry/data-connection/file-based-syncs/#optimize-file-based-syncs)""",
)
@click.option(
    "--import_mode", type=click.Choice(["SNAPSHOT", "APPEND", "UPDATE"]), required=True, help=""""""
)
@click.option(
    "--branch_name",
    type=str,
    required=False,
    help="""The branch name in the output dataset that will contain the imported data. Defaults to `master` for most enrollments. Can not be modified after the file import is created.""",
)
@click.option(
    "--subfolder",
    type=str,
    required=False,
    help="""A subfolder in the external system that will be imported. If not specified, defaults to the root folder of the external system.""",
)
@click.pass_obj
def connectivity_connection_file_import_op_create(
    client: FoundryClient,
    connection_rid: str,
    dataset_rid: str,
    display_name: str,
    file_import_filters: str,
    import_mode: typing.Literal["SNAPSHOT", "APPEND", "UPDATE"],
    branch_name: typing.Optional[str],
    subfolder: typing.Optional[str],
):
    """
    Creates a new FileImport.
    """
    result = client.connectivity.Connection.FileImport.create(
        connection_rid=connection_rid,
        dataset_rid=dataset_rid,
        display_name=display_name,
        file_import_filters=json.loads(file_import_filters),
        import_mode=import_mode,
        branch_name=branch_name,
        subfolder=subfolder,
    )
    click.echo(repr(result))


@connectivity_connection_file_import.command("delete")
@click.argument("connection_rid", type=str, required=True)
@click.argument("file_import_rid", type=str, required=True)
@click.pass_obj
def connectivity_connection_file_import_op_delete(
    client: FoundryClient,
    connection_rid: str,
    file_import_rid: str,
):
    """
    Delete the FileImport with the specified RID.
    Deleting the file import does not delete the destination dataset but the dataset will no longer
    be updated by this import.

    """
    result = client.connectivity.Connection.FileImport.delete(
        connection_rid=connection_rid,
        file_import_rid=file_import_rid,
    )
    click.echo(repr(result))


@connectivity_connection_file_import.command("execute")
@click.argument("connection_rid", type=str, required=True)
@click.argument("file_import_rid", type=str, required=True)
@click.pass_obj
def connectivity_connection_file_import_op_execute(
    client: FoundryClient,
    connection_rid: str,
    file_import_rid: str,
):
    """
    Executes the FileImport, which runs asynchronously as a [Foundry Build](https://palantir.com/docs/foundry/data-integration/builds/).
    The returned BuildRid can be used to check the status via the Orchestration API.

    """
    result = client.connectivity.Connection.FileImport.execute(
        connection_rid=connection_rid,
        file_import_rid=file_import_rid,
    )
    click.echo(repr(result))


@connectivity_connection_file_import.command("get")
@click.argument("connection_rid", type=str, required=True)
@click.argument("file_import_rid", type=str, required=True)
@click.pass_obj
def connectivity_connection_file_import_op_get(
    client: FoundryClient,
    connection_rid: str,
    file_import_rid: str,
):
    """
    Get the FileImport with the specified rid.
    """
    result = client.connectivity.Connection.FileImport.get(
        connection_rid=connection_rid,
        file_import_rid=file_import_rid,
    )
    click.echo(repr(result))


@connectivity_connection_file_import.command("list")
@click.argument("connection_rid", type=str, required=True)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.pass_obj
def connectivity_connection_file_import_op_list(
    client: FoundryClient,
    connection_rid: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    Lists all file imports defined for this connection.
    Only file imports that the user has permissions to view will be returned.

    """
    result = client.connectivity.Connection.FileImport.list(
        connection_rid=connection_rid,
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@connectivity_connection_file_import.command("replace")
@click.argument("connection_rid", type=str, required=True)
@click.argument("file_import_rid", type=str, required=True)
@click.option("--display_name", type=str, required=True, help="""""")
@click.option(
    "--file_import_filters",
    type=str,
    required=True,
    help="""Use filters to limit which files should be imported. Filters are applied in the order they are defined. A different ordering of filters may lead to a more optimized import. [Learn more about optimizing file imports.](https://palantir.com/docs/foundry/data-connection/file-based-syncs/#optimize-file-based-syncs)""",
)
@click.option(
    "--import_mode", type=click.Choice(["SNAPSHOT", "APPEND", "UPDATE"]), required=True, help=""""""
)
@click.option(
    "--subfolder",
    type=str,
    required=False,
    help="""A subfolder in the external system that will be imported. If not specified, defaults to the root folder of the external system.""",
)
@click.pass_obj
def connectivity_connection_file_import_op_replace(
    client: FoundryClient,
    connection_rid: str,
    file_import_rid: str,
    display_name: str,
    file_import_filters: str,
    import_mode: typing.Literal["SNAPSHOT", "APPEND", "UPDATE"],
    subfolder: typing.Optional[str],
):
    """
    Replace the FileImport with the specified rid.
    """
    result = client.connectivity.Connection.FileImport.replace(
        connection_rid=connection_rid,
        file_import_rid=file_import_rid,
        display_name=display_name,
        file_import_filters=json.loads(file_import_filters),
        import_mode=import_mode,
        subfolder=subfolder,
    )
    click.echo(repr(result))


@cli.group("core")
def core():
    pass


@cli.group("data_health")
def data_health():
    pass


@data_health.group("check")
def data_health_check():
    pass


@data_health_check.command("create")
@click.option("--config", type=str, required=True, help="""""")
@click.option("--intent", type=str, required=False, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def data_health_check_op_create(
    client: FoundryClient,
    config: str,
    intent: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Creates a new Check.
    """
    result = client.data_health.Check.create(
        config=json.loads(config),
        intent=intent,
        preview=preview,
    )
    click.echo(repr(result))


@data_health_check.command("delete")
@click.argument("check_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def data_health_check_op_delete(
    client: FoundryClient,
    check_rid: str,
    preview: typing.Optional[bool],
):
    """
    Delete the Check with the specified rid.
    """
    result = client.data_health.Check.delete(
        check_rid=check_rid,
        preview=preview,
    )
    click.echo(repr(result))


@data_health_check.command("get")
@click.argument("check_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def data_health_check_op_get(
    client: FoundryClient,
    check_rid: str,
    preview: typing.Optional[bool],
):
    """
    Get the Check with the specified rid.
    """
    result = client.data_health.Check.get(
        check_rid=check_rid,
        preview=preview,
    )
    click.echo(repr(result))


@data_health_check.command("replace")
@click.argument("check_rid", type=str, required=True)
@click.option("--config", type=str, required=True, help="""""")
@click.option("--intent", type=str, required=False, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def data_health_check_op_replace(
    client: FoundryClient,
    check_rid: str,
    config: str,
    intent: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Replace the Check with the specified rid. Changing the type of a check after it has been created is not supported.
    """
    result = client.data_health.Check.replace(
        check_rid=check_rid,
        config=json.loads(config),
        intent=intent,
        preview=preview,
    )
    click.echo(repr(result))


@data_health_check.group("check_report")
def data_health_check_check_report():
    pass


@data_health_check_check_report.command("get")
@click.argument("check_rid", type=str, required=True)
@click.argument("check_report_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def data_health_check_check_report_op_get(
    client: FoundryClient,
    check_rid: str,
    check_report_rid: str,
    preview: typing.Optional[bool],
):
    """
    Get the CheckReport with the specified rid.
    """
    result = client.data_health.Check.CheckReport.get(
        check_rid=check_rid,
        check_report_rid=check_report_rid,
        preview=preview,
    )
    click.echo(repr(result))


@data_health_check_check_report.command("get_latest")
@click.argument("check_rid", type=str, required=True)
@click.option(
    "--limit",
    type=int,
    required=False,
    help="""The maximum number of check reports to return. Defaults to 10.
Maximum allowed value is 100.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def data_health_check_check_report_op_get_latest(
    client: FoundryClient,
    check_rid: str,
    limit: typing.Optional[int],
    preview: typing.Optional[bool],
):
    """
    Get the most recent check reports for this Check. Reports are returned
    in reverse chronological order (most recent first).

    """
    result = client.data_health.Check.CheckReport.get_latest(
        check_rid=check_rid,
        limit=limit,
        preview=preview,
    )
    click.echo(repr(result))


@cli.group("datasets")
def datasets():
    pass


@datasets.group("view")
def datasets_view():
    pass


@datasets_view.command("add_backing_datasets")
@click.argument("view_dataset_rid", type=str, required=True)
@click.option("--backing_datasets", type=str, required=True, help="""""")
@click.option("--branch", type=str, required=False, help="""""")
@click.pass_obj
def datasets_view_op_add_backing_datasets(
    client: FoundryClient,
    view_dataset_rid: str,
    backing_datasets: str,
    branch: typing.Optional[str],
):
    """
    Adds one or more backing datasets to a View. Any duplicates with the same dataset RID and branch name are
    ignored.

    """
    result = client.datasets.View.add_backing_datasets(
        view_dataset_rid=view_dataset_rid,
        backing_datasets=json.loads(backing_datasets),
        branch=branch,
    )
    click.echo(repr(result))


@datasets_view.command("add_primary_key")
@click.argument("view_dataset_rid", type=str, required=True)
@click.option("--primary_key", type=str, required=True, help="""""")
@click.option("--branch", type=str, required=False, help="""""")
@click.pass_obj
def datasets_view_op_add_primary_key(
    client: FoundryClient,
    view_dataset_rid: str,
    primary_key: str,
    branch: typing.Optional[str],
):
    """
    Adds a primary key to a View that does not already have one. Primary keys are treated as
    guarantees provided by the creator of the dataset.

    """
    result = client.datasets.View.add_primary_key(
        view_dataset_rid=view_dataset_rid,
        primary_key=json.loads(primary_key),
        branch=branch,
    )
    click.echo(repr(result))


@datasets_view.command("create")
@click.option("--backing_datasets", type=str, required=True, help="""""")
@click.option("--parent_folder_rid", type=str, required=True, help="""""")
@click.option("--view_name", type=str, required=True, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The branch name of the View. If not specified, defaults to `master` for most enrollments.""",
)
@click.option("--primary_key", type=str, required=False, help="""""")
@click.pass_obj
def datasets_view_op_create(
    client: FoundryClient,
    backing_datasets: str,
    parent_folder_rid: str,
    view_name: str,
    branch: typing.Optional[str],
    primary_key: typing.Optional[str],
):
    """
    Create a new View.

    To read the View immediately, use
    [Create Build](https://palantir.com/docs/foundry/api/v2/orchestration-v2-resources/builds/create-build) with the returned
    `datasetRid` as a manual target on the View's branch, then wait for `SUCCEEDED` using
    [Get Build](https://palantir.com/docs/foundry/api/v2/orchestration-v2-resources/builds/get-build).

    """
    result = client.datasets.View.create(
        backing_datasets=json.loads(backing_datasets),
        parent_folder_rid=parent_folder_rid,
        view_name=view_name,
        branch=branch,
        primary_key=None if primary_key is None else json.loads(primary_key),
    )
    click.echo(repr(result))


@datasets_view.command("get")
@click.argument("view_dataset_rid", type=str, required=True)
@click.option("--branch", type=str, required=False, help="""""")
@click.pass_obj
def datasets_view_op_get(
    client: FoundryClient,
    view_dataset_rid: str,
    branch: typing.Optional[str],
):
    """
    Get metadata for a View.
    """
    result = client.datasets.View.get(
        view_dataset_rid=view_dataset_rid,
        branch=branch,
    )
    click.echo(repr(result))


@datasets_view.command("remove_backing_datasets")
@click.argument("view_dataset_rid", type=str, required=True)
@click.option("--backing_datasets", type=str, required=True, help="""""")
@click.option("--branch", type=str, required=False, help="""""")
@click.pass_obj
def datasets_view_op_remove_backing_datasets(
    client: FoundryClient,
    view_dataset_rid: str,
    backing_datasets: str,
    branch: typing.Optional[str],
):
    """
    Removes specified backing datasets from a View. Removing a dataset triggers a
    [SNAPSHOT](https://palantir.com/docs/foundry/data-integration/datasets#snapshot) transaction on the next update. If a
    specified dataset does not exist, no error is thrown.

    """
    result = client.datasets.View.remove_backing_datasets(
        view_dataset_rid=view_dataset_rid,
        backing_datasets=json.loads(backing_datasets),
        branch=branch,
    )
    click.echo(repr(result))


@datasets_view.command("replace_backing_datasets")
@click.argument("view_dataset_rid", type=str, required=True)
@click.option("--backing_datasets", type=str, required=True, help="""""")
@click.option("--branch", type=str, required=False, help="""""")
@click.pass_obj
def datasets_view_op_replace_backing_datasets(
    client: FoundryClient,
    view_dataset_rid: str,
    backing_datasets: str,
    branch: typing.Optional[str],
):
    """
    Replaces the backing datasets for a View. Removing any backing dataset triggers a
    [SNAPSHOT](https://palantir.com/docs/foundry/data-integration/datasets#snapshot) transaction the next time the View is updated.

    """
    result = client.datasets.View.replace_backing_datasets(
        view_dataset_rid=view_dataset_rid,
        backing_datasets=json.loads(backing_datasets),
        branch=branch,
    )
    click.echo(repr(result))


@datasets.group("dataset")
def datasets_dataset():
    pass


@datasets_dataset.command("create")
@click.option("--name", type=str, required=True, help="""""")
@click.option("--parent_folder_rid", type=str, required=True, help="""""")
@click.pass_obj
def datasets_dataset_op_create(
    client: FoundryClient,
    name: str,
    parent_folder_rid: str,
):
    """
    Creates a new Dataset. A default branch - `master` for most enrollments - will be created on the Dataset.

    """
    result = client.datasets.Dataset.create(
        name=name,
        parent_folder_rid=parent_folder_rid,
    )
    click.echo(repr(result))


@datasets_dataset.command("get")
@click.argument("dataset_rid", type=str, required=True)
@click.pass_obj
def datasets_dataset_op_get(
    client: FoundryClient,
    dataset_rid: str,
):
    """
    Get the Dataset with the specified rid.
    """
    result = client.datasets.Dataset.get(
        dataset_rid=dataset_rid,
    )
    click.echo(repr(result))


@datasets_dataset.command("get_health_check_reports")
@click.argument("dataset_rid", type=str, required=True)
@click.option(
    "--branch_name",
    type=str,
    required=False,
    help="""The name of the Branch. If none is provided, the default Branch name - `master` for most enrollments - will be used.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def datasets_dataset_op_get_health_check_reports(
    client: FoundryClient,
    dataset_rid: str,
    branch_name: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Get the most recent Data Health Check report for each check configured on the given Dataset.
    Returns one report per check, representing the current health status of the dataset.

    To get the list of checks configured on a Dataset, use
    [Get Dataset Health Checks](https://palantir.com/docs/foundry/api/datasets/get-dataset-health-checks/).
    For the full report history of a specific check, use
    [Get Latest Check Reports](https://palantir.com/docs/foundry/api/v2/data-health-v2-resources/checks/get-latest-check-reports).

    """
    result = client.datasets.Dataset.get_health_check_reports(
        dataset_rid=dataset_rid,
        branch_name=branch_name,
        preview=preview,
    )
    click.echo(repr(result))


@datasets_dataset.command("get_health_checks")
@click.argument("dataset_rid", type=str, required=True)
@click.option(
    "--branch_name",
    type=str,
    required=False,
    help="""The name of the Branch. If none is provided, the default Branch name - `master` for most enrollments - will be used.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def datasets_dataset_op_get_health_checks(
    client: FoundryClient,
    dataset_rid: str,
    branch_name: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Get the RIDs of the Data Health Checks that are configured for the given Dataset.

    """
    result = client.datasets.Dataset.get_health_checks(
        dataset_rid=dataset_rid,
        branch_name=branch_name,
        preview=preview,
    )
    click.echo(repr(result))


@datasets_dataset.command("get_schedules")
@click.argument("dataset_rid", type=str, required=True)
@click.option(
    "--branch_name",
    type=str,
    required=False,
    help="""The name of the Branch. If none is provided, the default Branch name - `master` for most enrollments - will be used.
""",
)
@click.option("--page_size", type=int, required=False, help="""""")
@click.option("--page_token", type=str, required=False, help="""""")
@click.pass_obj
def datasets_dataset_op_get_schedules(
    client: FoundryClient,
    dataset_rid: str,
    branch_name: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    Get the RIDs of the Schedules that target the given Dataset.

    Note: It may take up to an hour for recent changes to schedules to be reflected in this response,
    especially for schedules managed by Marketplace. This operation will return outdated results in the
    meantime.

    """
    result = client.datasets.Dataset.get_schedules(
        dataset_rid=dataset_rid,
        branch_name=branch_name,
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@datasets_dataset.command("get_schema")
@click.argument("dataset_rid", type=str, required=True)
@click.option("--branch_name", type=str, required=False, help="""""")
@click.option(
    "--end_transaction_rid",
    type=str,
    required=False,
    help="""The Resource Identifier (RID) of the end Transaction. If a user does not provide a value, the RID of the latest committed transaction will be used.
""",
)
@click.option(
    "--version_id",
    type=str,
    required=False,
    help="""The schema version that should be used. If none is provided, the latest version will be used.
""",
)
@click.pass_obj
def datasets_dataset_op_get_schema(
    client: FoundryClient,
    dataset_rid: str,
    branch_name: typing.Optional[str],
    end_transaction_rid: typing.Optional[str],
    version_id: typing.Optional[str],
):
    """
    Gets a dataset's schema. If no `endTransactionRid` is provided, the latest committed version will be used.

    """
    result = client.datasets.Dataset.get_schema(
        dataset_rid=dataset_rid,
        branch_name=branch_name,
        end_transaction_rid=end_transaction_rid,
        version_id=version_id,
    )
    click.echo(repr(result))


@datasets_dataset.command("get_schema_batch")
@click.argument("body", type=str, required=True)
@click.pass_obj
def datasets_dataset_op_get_schema_batch(
    client: FoundryClient,
    body: str,
):
    """
    Fetch schemas for multiple datasets in a single request. Datasets not found
    or inaccessible to the user will be omitted from the response.


    The maximum batch size for this endpoint is 1000.
    """
    result = client.datasets.Dataset.get_schema_batch(
        body=json.loads(body),
    )
    click.echo(repr(result))


@datasets_dataset.command("jobs")
@click.argument("dataset_rid", type=str, required=True)
@click.option("--order_by", type=str, required=True, help="""""")
@click.option(
    "--branch_name",
    type=str,
    required=False,
    help="""The name of the Branch. If none is provided, the default Branch name - `master` for most enrollments - will be used.
""",
)
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""Max number of results to return. A limit of 1000 on if no limit is supplied in the search request
""",
)
@click.option("--page_token", type=str, required=False, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option("--where", type=str, required=False, help="""""")
@click.pass_obj
def datasets_dataset_op_jobs(
    client: FoundryClient,
    dataset_rid: str,
    order_by: str,
    branch_name: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
    where: typing.Optional[str],
):
    """
    Get the RIDs of the Jobs for the given dataset. By default, returned Jobs are sorted in descending order by the Job start time.

    """
    result = client.datasets.Dataset.jobs(
        dataset_rid=dataset_rid,
        order_by=json.loads(order_by),
        branch_name=branch_name,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
        where=None if where is None else json.loads(where),
    )
    click.echo(repr(result))


@datasets_dataset.command("put_schema")
@click.argument("dataset_rid", type=str, required=True)
@click.option(
    "--schema",
    type=str,
    required=True,
    help="""The schema that will be added.
""",
)
@click.option("--branch_name", type=str, required=False, help="""""")
@click.option(
    "--dataframe_reader",
    type=click.Choice(["AVRO", "CSV", "PARQUET", "DATASOURCE"]),
    required=False,
    help="""The dataframe reader used for reading the dataset schema. Defaults to PARQUET.""",
)
@click.option(
    "--end_transaction_rid",
    type=str,
    required=False,
    help="""The Resource Identifier (RID) of the end Transaction.
""",
)
@click.pass_obj
def datasets_dataset_op_put_schema(
    client: FoundryClient,
    dataset_rid: str,
    schema: str,
    branch_name: typing.Optional[str],
    dataframe_reader: typing.Optional[typing.Literal["AVRO", "CSV", "PARQUET", "DATASOURCE"]],
    end_transaction_rid: typing.Optional[str],
):
    """
    Adds a schema on an existing dataset using a PUT request.

    """
    result = client.datasets.Dataset.put_schema(
        dataset_rid=dataset_rid,
        schema=json.loads(schema),
        branch_name=branch_name,
        dataframe_reader=dataframe_reader,
        end_transaction_rid=end_transaction_rid,
    )
    click.echo(repr(result))


@datasets_dataset.command("read_table")
@click.argument("dataset_rid", type=str, required=True)
@click.option(
    "--format",
    type=click.Choice(["ARROW", "CSV"]),
    required=True,
    help="""The export format. Must be `ARROW` or `CSV`.
""",
)
@click.option(
    "--branch_name",
    type=str,
    required=False,
    help="""The name of the Branch.
""",
)
@click.option(
    "--columns",
    type=str,
    required=False,
    help="""A subset of the dataset columns to include in the result. Defaults to all columns.
""",
)
@click.option(
    "--end_transaction_rid",
    type=str,
    required=False,
    help="""The Resource Identifier (RID) of the end Transaction.
""",
)
@click.option(
    "--row_limit",
    type=int,
    required=False,
    help="""A limit on the number of rows to return. Note that row ordering is non-deterministic.
""",
)
@click.option(
    "--start_transaction_rid",
    type=str,
    required=False,
    help="""The Resource Identifier (RID) of the start Transaction.
""",
)
@click.pass_obj
def datasets_dataset_op_read_table(
    client: FoundryClient,
    dataset_rid: str,
    format: typing.Literal["ARROW", "CSV"],
    branch_name: typing.Optional[str],
    columns: typing.Optional[str],
    end_transaction_rid: typing.Optional[str],
    row_limit: typing.Optional[int],
    start_transaction_rid: typing.Optional[str],
):
    """
    Gets the content of a dataset as a table in the specified format.

    This endpoint currently does not support views (virtual datasets composed of other datasets).

    """
    result = client.datasets.Dataset.read_table(
        dataset_rid=dataset_rid,
        format=format,
        branch_name=branch_name,
        columns=None if columns is None else json.loads(columns),
        end_transaction_rid=end_transaction_rid,
        row_limit=row_limit,
        start_transaction_rid=start_transaction_rid,
    )
    click.echo(result)


@datasets_dataset.command("transactions")
@click.argument("dataset_rid", type=str, required=True)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def datasets_dataset_op_transactions(
    client: FoundryClient,
    dataset_rid: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Get the Transaction history for the given Dataset. When requesting all transactions, the endpoint returns them in reverse chronological order.

    """
    result = client.datasets.Dataset.transactions(
        dataset_rid=dataset_rid,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
    )
    click.echo(repr(result))


@datasets_dataset.group("file")
def datasets_dataset_file():
    pass


@datasets_dataset_file.command("content")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("file_path", type=str, required=True)
@click.option(
    "--branch_name",
    type=str,
    required=False,
    help="""The name of the Branch that contains the File. Defaults to `master` for most enrollments.
""",
)
@click.option(
    "--end_transaction_rid",
    type=str,
    required=False,
    help="""The Resource Identifier (RID) of the end Transaction.
""",
)
@click.option(
    "--start_transaction_rid",
    type=str,
    required=False,
    help="""The Resource Identifier (RID) of the start Transaction.
""",
)
@click.pass_obj
def datasets_dataset_file_op_content(
    client: FoundryClient,
    dataset_rid: str,
    file_path: str,
    branch_name: typing.Optional[str],
    end_transaction_rid: typing.Optional[str],
    start_transaction_rid: typing.Optional[str],
):
    """
    Gets the content of a File contained in a Dataset. By default this retrieves the file's content from the latest
    view of the default branch - `master` for most enrollments.
    #### Advanced Usage
    See [Datasets Core Concepts](https://palantir.com/docs/foundry/data-integration/datasets/) for details on using branches and transactions.
    To **get a file's content from a specific Branch** specify the Branch's name as `branchName`. This will
    retrieve the content for the most recent version of the file since the latest snapshot transaction, or the
    earliest ancestor transaction of the branch if there are no snapshot transactions.
    To **get a file's content from the resolved view of a transaction** specify the Transaction's resource identifier
    as `endTransactionRid`. This will retrieve the content for the most recent version of the file since the latest
    snapshot transaction, or the earliest ancestor transaction if there are no snapshot transactions.
    To **get a file's content from the resolved view of a range of transactions** specify the the start transaction's
    resource identifier as `startTransactionRid` and the end transaction's resource identifier as `endTransactionRid`.
    This will retrieve the content for the most recent version of the file since the `startTransactionRid` up to the
    `endTransactionRid`. Note that an intermediate snapshot transaction will remove all files from the view. Behavior
    is undefined when the start and end transactions do not belong to the same root-to-leaf path.
    To **get a file's content from a specific transaction** specify the Transaction's resource identifier as both the
    `startTransactionRid` and `endTransactionRid`.

    """
    result = client.datasets.Dataset.File.content(
        dataset_rid=dataset_rid,
        file_path=file_path,
        branch_name=branch_name,
        end_transaction_rid=end_transaction_rid,
        start_transaction_rid=start_transaction_rid,
    )
    click.echo(result)


@datasets_dataset_file.command("delete")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("file_path", type=str, required=True)
@click.option(
    "--branch_name",
    type=str,
    required=False,
    help="""The name of the Branch on which to delete the File. Defaults to `master` for most enrollments.
""",
)
@click.option(
    "--transaction_rid",
    type=str,
    required=False,
    help="""The Resource Identifier (RID) of the open delete Transaction on which to delete the File.
""",
)
@click.pass_obj
def datasets_dataset_file_op_delete(
    client: FoundryClient,
    dataset_rid: str,
    file_path: str,
    branch_name: typing.Optional[str],
    transaction_rid: typing.Optional[str],
):
    """
    Deletes a File from a Dataset. By default the file is deleted in a new transaction on the default
    branch - `master` for most enrollments. The file will still be visible on historical views.
    #### Advanced Usage
    See [Datasets Core Concepts](https://palantir.com/docs/foundry/data-integration/datasets/) for details on using branches and transactions.
    To **delete a File from a specific Branch** specify the Branch's name as `branchName`. A new delete Transaction
    will be created and committed on this branch.
    To **delete a File using a manually opened Transaction**, specify the Transaction's resource identifier
    as `transactionRid`. The transaction must be of type `DELETE`. This is useful for deleting multiple files in a
    single transaction. See [createTransaction](https://palantir.com/docs/foundry/api/datasets-resources/transactions/create-transaction/) to
    open a transaction.

    """
    result = client.datasets.Dataset.File.delete(
        dataset_rid=dataset_rid,
        file_path=file_path,
        branch_name=branch_name,
        transaction_rid=transaction_rid,
    )
    click.echo(repr(result))


@datasets_dataset_file.command("get")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("file_path", type=str, required=True)
@click.option(
    "--branch_name",
    type=str,
    required=False,
    help="""The name of the Branch that contains the File. Defaults to `master` for most enrollments.
""",
)
@click.option(
    "--end_transaction_rid",
    type=str,
    required=False,
    help="""The Resource Identifier (RID) of the end Transaction.
""",
)
@click.option(
    "--start_transaction_rid",
    type=str,
    required=False,
    help="""The Resource Identifier (RID) of the start Transaction.
""",
)
@click.pass_obj
def datasets_dataset_file_op_get(
    client: FoundryClient,
    dataset_rid: str,
    file_path: str,
    branch_name: typing.Optional[str],
    end_transaction_rid: typing.Optional[str],
    start_transaction_rid: typing.Optional[str],
):
    """
    Gets metadata about a File contained in a Dataset. By default this retrieves the file's metadata from the latest
    view of the default branch - `master` for most enrollments.
    #### Advanced Usage
    See [Datasets Core Concepts](https://palantir.com/docs/foundry/data-integration/datasets/) for details on using branches and transactions.
    To **get a file's metadata from a specific Branch** specify the Branch's name as `branchName`. This will
    retrieve metadata for the most recent version of the file since the latest snapshot transaction, or the earliest
    ancestor transaction of the branch if there are no snapshot transactions.
    To **get a file's metadata from the resolved view of a transaction** specify the Transaction's resource identifier
    as `endTransactionRid`. This will retrieve metadata for the most recent version of the file since the latest snapshot
    transaction, or the earliest ancestor transaction if there are no snapshot transactions.
    To **get a file's metadata from the resolved view of a range of transactions** specify the the start transaction's
    resource identifier as `startTransactionRid` and the end transaction's resource identifier as `endTransactionRid`.
    This will retrieve metadata for the most recent version of the file since the `startTransactionRid` up to the
    `endTransactionRid`. Behavior is undefined when the start and end transactions do not belong to the same root-to-leaf path.
    To **get a file's metadata from a specific transaction** specify the Transaction's resource identifier as both the
    `startTransactionRid` and `endTransactionRid`.

    """
    result = client.datasets.Dataset.File.get(
        dataset_rid=dataset_rid,
        file_path=file_path,
        branch_name=branch_name,
        end_transaction_rid=end_transaction_rid,
        start_transaction_rid=start_transaction_rid,
    )
    click.echo(repr(result))


@datasets_dataset_file.command("list")
@click.argument("dataset_rid", type=str, required=True)
@click.option(
    "--branch_name",
    type=str,
    required=False,
    help="""The name of the Branch on which to list Files. Defaults to `master` for most enrollments.
""",
)
@click.option(
    "--end_transaction_rid",
    type=str,
    required=False,
    help="""The Resource Identifier (RID) of the end Transaction.
""",
)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.option(
    "--path_prefix",
    type=str,
    required=False,
    help="""When present returns only files in the dataset whose path starts with this value. If pathPrefix matches a file exactly, returns just that file.
""",
)
@click.option(
    "--start_transaction_rid",
    type=str,
    required=False,
    help="""The Resource Identifier (RID) of the start Transaction.
""",
)
@click.pass_obj
def datasets_dataset_file_op_list(
    client: FoundryClient,
    dataset_rid: str,
    branch_name: typing.Optional[str],
    end_transaction_rid: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    path_prefix: typing.Optional[str],
    start_transaction_rid: typing.Optional[str],
):
    """
    Lists Files contained in a Dataset. By default files are listed on the latest view of the default
    branch - `master` for most enrollments.
    #### Advanced Usage
    See [Datasets Core Concepts](https://palantir.com/docs/foundry/data-integration/datasets/) for details on using branches and transactions.
    To **list files on a specific Branch** specify the Branch's name as `branchName`. This will include the most
    recent version of all files since the latest snapshot transaction, or the earliest ancestor transaction of the
    branch if there are no snapshot transactions.
    To **list files on the resolved view of a transaction** specify the Transaction's resource identifier
    as `endTransactionRid`. This will include the most recent version of all files since the latest snapshot
    transaction, or the earliest ancestor transaction if there are no snapshot transactions.
    To **list files on the resolved view of a range of transactions** specify the the start transaction's resource
    identifier as `startTransactionRid` and the end transaction's resource identifier as `endTransactionRid`. This
    will include the most recent version of all files since the `startTransactionRid` up to the `endTransactionRid`.
    Note that an intermediate snapshot transaction will remove all files from the view. Behavior is undefined when
    the start and end transactions do not belong to the same root-to-leaf path.
    To **list files on a specific transaction** specify the Transaction's resource identifier as both the
    `startTransactionRid` and `endTransactionRid`. This will include only files that were modified as part of that
    Transaction.

    """
    result = client.datasets.Dataset.File.list(
        dataset_rid=dataset_rid,
        branch_name=branch_name,
        end_transaction_rid=end_transaction_rid,
        page_size=page_size,
        page_token=page_token,
        path_prefix=path_prefix,
        start_transaction_rid=start_transaction_rid,
    )
    click.echo(repr(result))


@datasets_dataset_file.command("upload")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("file_path", type=str, required=True)
@click.argument("body", type=click.File("rb"), required=True)
@click.option(
    "--branch_name",
    type=str,
    required=False,
    help="""The name of the Branch on which to upload the File. Defaults to `master` for most enrollments.
""",
)
@click.option(
    "--transaction_rid",
    type=str,
    required=False,
    help="""The Resource Identifier (RID) of the open Transaction on which to upload the File.
""",
)
@click.option(
    "--transaction_type",
    type=click.Choice(["APPEND", "UPDATE", "SNAPSHOT", "DELETE"]),
    required=False,
    help="""The type of the Transaction to create when using branchName. Defaults to `UPDATE`.
""",
)
@click.pass_obj
def datasets_dataset_file_op_upload(
    client: FoundryClient,
    dataset_rid: str,
    file_path: str,
    body: io.BufferedReader,
    branch_name: typing.Optional[str],
    transaction_rid: typing.Optional[str],
    transaction_type: typing.Optional[typing.Literal["APPEND", "UPDATE", "SNAPSHOT", "DELETE"]],
):
    """
    Uploads a File to an existing Dataset.
    The body of the request must contain the binary content of the file and the `Content-Type` header must be `application/octet-stream`.
    By default the file is uploaded to a new transaction on the default branch - `master` for most enrollments.
    If the file already exists only the most recent version will be visible in the updated view.
    #### Advanced Usage
    See [Datasets Core Concepts](https://palantir.com/docs/foundry/data-integration/datasets/) for details on using branches and transactions.
    To **upload a file to a specific Branch** specify the Branch's name as `branchName`. A new transaction will
    be created and committed on this branch. By default the TransactionType will be `UPDATE`, to override this
    default specify `transactionType` in addition to `branchName`.
    See [createBranch](https://palantir.com/docs/foundry/api/datasets-resources/branches/create-branch/) to create a custom branch.
    To **upload a file on a manually opened transaction** specify the Transaction's resource identifier as
    `transactionRid`. This is useful for uploading multiple files in a single transaction.
    See [createTransaction](https://palantir.com/docs/foundry/api/datasets-resources/transactions/create-transaction/) to open a transaction.

    """
    result = client.datasets.Dataset.File.upload(
        dataset_rid=dataset_rid,
        file_path=file_path,
        body=body.read(),
        branch_name=branch_name,
        transaction_rid=transaction_rid,
        transaction_type=transaction_type,
    )
    click.echo(repr(result))


@datasets_dataset.group("transaction")
def datasets_dataset_transaction():
    pass


@datasets_dataset_transaction.command("abort")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("transaction_rid", type=str, required=True)
@click.pass_obj
def datasets_dataset_transaction_op_abort(
    client: FoundryClient,
    dataset_rid: str,
    transaction_rid: str,
):
    """
    Aborts an open Transaction. File modifications made on this Transaction are not preserved and the Branch is
    not updated.

    """
    result = client.datasets.Dataset.Transaction.abort(
        dataset_rid=dataset_rid,
        transaction_rid=transaction_rid,
    )
    click.echo(repr(result))


@datasets_dataset_transaction.command("build")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("transaction_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def datasets_dataset_transaction_op_build(
    client: FoundryClient,
    dataset_rid: str,
    transaction_rid: str,
    preview: typing.Optional[bool],
):
    """
    Get the [Build](https://palantir.com/docs/foundry/data-integration/builds#builds) that computed the
    given Transaction. Not all Transactions have an associated Build. For example, if a Dataset
    is updated by a User uploading a CSV file into the browser, no Build will be tied to the Transaction.

    """
    result = client.datasets.Dataset.Transaction.build(
        dataset_rid=dataset_rid,
        transaction_rid=transaction_rid,
        preview=preview,
    )
    click.echo(repr(result))


@datasets_dataset_transaction.command("commit")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("transaction_rid", type=str, required=True)
@click.pass_obj
def datasets_dataset_transaction_op_commit(
    client: FoundryClient,
    dataset_rid: str,
    transaction_rid: str,
):
    """
    Commits an open Transaction. File modifications made on this Transaction are preserved and the Branch is
    updated to point to the Transaction.

    """
    result = client.datasets.Dataset.Transaction.commit(
        dataset_rid=dataset_rid,
        transaction_rid=transaction_rid,
    )
    click.echo(repr(result))


@datasets_dataset_transaction.command("create")
@click.argument("dataset_rid", type=str, required=True)
@click.option(
    "--transaction_type",
    type=click.Choice(["APPEND", "UPDATE", "SNAPSHOT", "DELETE"]),
    required=True,
    help="""""",
)
@click.option(
    "--branch_name",
    type=str,
    required=False,
    help="""The name of the Branch on which to create the Transaction. Defaults to `master` for most enrollments.
""",
)
@click.pass_obj
def datasets_dataset_transaction_op_create(
    client: FoundryClient,
    dataset_rid: str,
    transaction_type: typing.Literal["APPEND", "UPDATE", "SNAPSHOT", "DELETE"],
    branch_name: typing.Optional[str],
):
    """
    Creates a Transaction on a Branch of a Dataset.

    """
    result = client.datasets.Dataset.Transaction.create(
        dataset_rid=dataset_rid,
        transaction_type=transaction_type,
        branch_name=branch_name,
    )
    click.echo(repr(result))


@datasets_dataset_transaction.command("get")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("transaction_rid", type=str, required=True)
@click.pass_obj
def datasets_dataset_transaction_op_get(
    client: FoundryClient,
    dataset_rid: str,
    transaction_rid: str,
):
    """
    Gets a Transaction of a Dataset.

    """
    result = client.datasets.Dataset.Transaction.get(
        dataset_rid=dataset_rid,
        transaction_rid=transaction_rid,
    )
    click.echo(repr(result))


@datasets_dataset_transaction.command("job")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("transaction_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def datasets_dataset_transaction_op_job(
    client: FoundryClient,
    dataset_rid: str,
    transaction_rid: str,
    preview: typing.Optional[bool],
):
    """
    Get the [Job](https://palantir.com/docs/foundry/data-integration/builds#jobs-and-jobspecs) that computed the
    given Transaction. Not all Transactions have an associated Job. For example, if a Dataset
    is updated by a User uploading a CSV file into the browser, no Job will be tied to the Transaction.

    """
    result = client.datasets.Dataset.Transaction.job(
        dataset_rid=dataset_rid,
        transaction_rid=transaction_rid,
        preview=preview,
    )
    click.echo(repr(result))


@datasets_dataset.group("branch")
def datasets_dataset_branch():
    pass


@datasets_dataset_branch.command("create")
@click.argument("dataset_rid", type=str, required=True)
@click.option("--name", type=str, required=True, help="""""")
@click.option(
    "--transaction_rid",
    type=str,
    required=False,
    help="""The most recent OPEN or COMMITTED transaction on the branch. This will never be an ABORTED transaction.""",
)
@click.pass_obj
def datasets_dataset_branch_op_create(
    client: FoundryClient,
    dataset_rid: str,
    name: str,
    transaction_rid: typing.Optional[str],
):
    """
    Creates a branch on an existing dataset. A branch may optionally point to a (committed) transaction.

    """
    result = client.datasets.Dataset.Branch.create(
        dataset_rid=dataset_rid,
        name=name,
        transaction_rid=transaction_rid,
    )
    click.echo(repr(result))


@datasets_dataset_branch.command("delete")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("branch_name", type=str, required=True)
@click.pass_obj
def datasets_dataset_branch_op_delete(
    client: FoundryClient,
    dataset_rid: str,
    branch_name: str,
):
    """
    Deletes the Branch with the given BranchName.

    """
    result = client.datasets.Dataset.Branch.delete(
        dataset_rid=dataset_rid,
        branch_name=branch_name,
    )
    click.echo(repr(result))


@datasets_dataset_branch.command("get")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("branch_name", type=str, required=True)
@click.pass_obj
def datasets_dataset_branch_op_get(
    client: FoundryClient,
    dataset_rid: str,
    branch_name: str,
):
    """
    Get a Branch of a Dataset.

    """
    result = client.datasets.Dataset.Branch.get(
        dataset_rid=dataset_rid,
        branch_name=branch_name,
    )
    click.echo(repr(result))


@datasets_dataset_branch.command("list")
@click.argument("dataset_rid", type=str, required=True)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.pass_obj
def datasets_dataset_branch_op_list(
    client: FoundryClient,
    dataset_rid: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    Lists the Branches of a Dataset.

    """
    result = client.datasets.Dataset.Branch.list(
        dataset_rid=dataset_rid,
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@datasets_dataset_branch.command("transactions")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("branch_name", type=str, required=True)
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""The default pageSize is 20 transactions and the maximum allowed pageSize is 50 transactions
""",
)
@click.option("--page_token", type=str, required=False, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def datasets_dataset_branch_op_transactions(
    client: FoundryClient,
    dataset_rid: str,
    branch_name: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Get the Transaction history for the given Dataset. When requesting all transactions, the endpoint returns them in reverse chronological order.

    """
    result = client.datasets.Dataset.Branch.transactions(
        dataset_rid=dataset_rid,
        branch_name=branch_name,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
    )
    click.echo(repr(result))


@cli.group("filesystem")
def filesystem():
    pass


@filesystem.group("space")
def filesystem_space():
    pass


@filesystem_space.command("create")
@click.option(
    "--deletion_policy_organizations",
    type=str,
    required=True,
    help="""By default, this Space will use a Last Out deletion policy, meaning that this Space and its projects will be deleted when the last Organization listed here is deleted. Only Organizations in the Space's Enrollment can be included here.
""",
)
@click.option("--display_name", type=str, required=True, help="""""")
@click.option(
    "--enrollment_rid",
    type=str,
    required=True,
    help="""The RID of the Enrollment that this Space belongs to.
""",
)
@click.option(
    "--organizations",
    type=str,
    required=True,
    help="""The list of Organizations that are provisioned access to this Space. In order to access this Space, a user must be a member of at least one of these Organizations.
""",
)
@click.option(
    "--default_role_set_id",
    type=str,
    required=False,
    help="""The ID of the default Role Set for this Space, which defines the set of roles that Projects in this Space must use. If not provided, the default Role Set for Projects will be used.
""",
)
@click.option("--description", type=str, required=False, help="""The description of the Space.""")
@click.option(
    "--file_system_id",
    type=str,
    required=False,
    help="""The ID of the Filesystem for this Space, which is where the contents of the Space are stored. If not provided, the default Filesystem for this Enrollment will be used.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--resource_queue_rid",
    type=str,
    required=False,
    help="""The RID of the default Resource Queue for new Projects in this Space. If omitted when creating a Space, Project creation can fail on enrollments with resource queues enabled. If omitted when replacing a Space, the existing queue is preserved.""",
)
@click.option(
    "--usage_account_rid",
    type=str,
    required=False,
    help="""The RID of the Usage Account for this Space. Resource usage for projects in this space will accrue to this Usage Account by default. If not provided, the default Usage Account for this Enrollment will be used.""",
)
@click.pass_obj
def filesystem_space_op_create(
    client: FoundryClient,
    deletion_policy_organizations: str,
    display_name: str,
    enrollment_rid: str,
    organizations: str,
    default_role_set_id: typing.Optional[str],
    description: typing.Optional[str],
    file_system_id: typing.Optional[str],
    preview: typing.Optional[bool],
    resource_queue_rid: typing.Optional[str],
    usage_account_rid: typing.Optional[str],
):
    """
    Creates a new Space.
    """
    result = client.filesystem.Space.create(
        deletion_policy_organizations=json.loads(deletion_policy_organizations),
        display_name=display_name,
        enrollment_rid=enrollment_rid,
        organizations=json.loads(organizations),
        default_role_set_id=default_role_set_id,
        description=description,
        file_system_id=file_system_id,
        preview=preview,
        resource_queue_rid=resource_queue_rid,
        usage_account_rid=usage_account_rid,
    )
    click.echo(repr(result))


@filesystem_space.command("delete")
@click.argument("space_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def filesystem_space_op_delete(
    client: FoundryClient,
    space_rid: str,
    preview: typing.Optional[bool],
):
    """
    Delete the space. This will only work if the Space is empty, meaning any Projects or resources have been deleted first.

    """
    result = client.filesystem.Space.delete(
        space_rid=space_rid,
        preview=preview,
    )
    click.echo(repr(result))


@filesystem_space.command("get")
@click.argument("space_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def filesystem_space_op_get(
    client: FoundryClient,
    space_rid: str,
    preview: typing.Optional[bool],
):
    """
    Get the Space with the specified rid.
    """
    result = client.filesystem.Space.get(
        space_rid=space_rid,
        preview=preview,
    )
    click.echo(repr(result))


@filesystem_space.command("list")
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.pass_obj
def filesystem_space_op_list(
    client: FoundryClient,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    Lists all Spaces.

    This is a paged endpoint. Each page may be smaller or larger than the requested page size. However, it is guaranteed that if there are more results available, the `nextPageToken` field will be populated. To get the next page, make the same request again, but set the value of the `pageToken` query parameter to be value of the `nextPageToken` value of the previous response. If there is no `nextPageToken` field in the response, you are on the last page.
    """
    result = client.filesystem.Space.list(
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@filesystem_space.command("replace")
@click.argument("space_rid", type=str, required=True)
@click.option("--display_name", type=str, required=True, help="""""")
@click.option(
    "--default_role_set_id",
    type=str,
    required=False,
    help="""The ID of the default Role Set for this Space, which defines the set of roles that Projects in this Space must use. If not provided, the default Role Set for Projects will be used.
""",
)
@click.option("--description", type=str, required=False, help="""The description of the Space.""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--resource_queue_rid",
    type=str,
    required=False,
    help="""The RID of the default Resource Queue for new Projects in this Space. If omitted when creating a Space, Project creation can fail on enrollments with resource queues enabled. If omitted when replacing a Space, the existing queue is preserved.""",
)
@click.option(
    "--usage_account_rid",
    type=str,
    required=False,
    help="""The RID of the Usage Account for this Space. Resource usage for projects in this space will accrue to this Usage Account by default. If not provided, the default Usage Account for this Enrollment will be used.""",
)
@click.pass_obj
def filesystem_space_op_replace(
    client: FoundryClient,
    space_rid: str,
    display_name: str,
    default_role_set_id: typing.Optional[str],
    description: typing.Optional[str],
    preview: typing.Optional[bool],
    resource_queue_rid: typing.Optional[str],
    usage_account_rid: typing.Optional[str],
):
    """
    Replace the Space with the specified rid.
    """
    result = client.filesystem.Space.replace(
        space_rid=space_rid,
        display_name=display_name,
        default_role_set_id=default_role_set_id,
        description=description,
        preview=preview,
        resource_queue_rid=resource_queue_rid,
        usage_account_rid=usage_account_rid,
    )
    click.echo(repr(result))


@filesystem.group("resource")
def filesystem_resource():
    pass


@filesystem_resource.command("add_markings")
@click.argument("resource_rid", type=str, required=True)
@click.option("--marking_ids", type=str, required=True, help="""""")
@click.pass_obj
def filesystem_resource_op_add_markings(
    client: FoundryClient,
    resource_rid: str,
    marking_ids: str,
):
    """
    Adds a list of Markings to a resource.
    """
    result = client.filesystem.Resource.add_markings(
        resource_rid=resource_rid,
        marking_ids=json.loads(marking_ids),
    )
    click.echo(repr(result))


@filesystem_resource.command("delete")
@click.argument("resource_rid", type=str, required=True)
@click.pass_obj
def filesystem_resource_op_delete(
    client: FoundryClient,
    resource_rid: str,
):
    """
    Move the given resource to the trash. Following this operation, the resource can be restored, using the
    `restore` operation, or permanently deleted using the `permanentlyDelete` operation.

    """
    result = client.filesystem.Resource.delete(
        resource_rid=resource_rid,
    )
    click.echo(repr(result))


@filesystem_resource.command("get")
@click.argument("resource_rid", type=str, required=True)
@click.pass_obj
def filesystem_resource_op_get(
    client: FoundryClient,
    resource_rid: str,
):
    """
    Get the Resource with the specified rid.
    """
    result = client.filesystem.Resource.get(
        resource_rid=resource_rid,
    )
    click.echo(repr(result))


@filesystem_resource.command("get_access_requirements")
@click.argument("resource_rid", type=str, required=True)
@click.pass_obj
def filesystem_resource_op_get_access_requirements(
    client: FoundryClient,
    resource_rid: str,
):
    """
    Returns a list of access requirements a user needs in order to view a resource. Access requirements are
    composed of Organizations and Markings, and can either be applied directly to the resource or inherited.

    """
    result = client.filesystem.Resource.get_access_requirements(
        resource_rid=resource_rid,
    )
    click.echo(repr(result))


@filesystem_resource.command("get_batch")
@click.argument("body", type=str, required=True)
@click.pass_obj
def filesystem_resource_op_get_batch(
    client: FoundryClient,
    body: str,
):
    """
    Fetches multiple resources in a single request.
    Returns a map from RID to the corresponding resource. If a resource does not exist, or if it is a root folder or space, its RID will not be included in the map.
    At most 1,000 resources should be requested at once.


    The maximum batch size for this endpoint is 1000.
    """
    result = client.filesystem.Resource.get_batch(
        body=json.loads(body),
    )
    click.echo(repr(result))


@filesystem_resource.command("get_by_path")
@click.option(
    "--path",
    type=str,
    required=True,
    help="""The path to the resource. The leading slash is optional.""",
)
@click.pass_obj
def filesystem_resource_op_get_by_path(
    client: FoundryClient,
    path: str,
):
    """
    Get a resource by its absolute path.
    """
    result = client.filesystem.Resource.get_by_path(
        path=path,
    )
    click.echo(repr(result))


@filesystem_resource.command("get_by_path_batch")
@click.argument("body", type=str, required=True)
@click.pass_obj
def filesystem_resource_op_get_by_path_batch(
    client: FoundryClient,
    body: str,
):
    """
    Gets multiple resources by their absolute paths.
    Returns a list of resources. If a path does not exist, is inaccessible, or refers to
    a root folder or space, it will not be included in the response.
    At most 1,000 paths should be requested at once.


    The maximum batch size for this endpoint is 1000.
    """
    result = client.filesystem.Resource.get_by_path_batch(
        body=json.loads(body),
    )
    click.echo(repr(result))


@filesystem_resource.command("get_recently_viewed")
@click.option(
    "--limit",
    type=int,
    required=False,
    help="""The maximum number of recently viewed resources to return. Defaults to 100,
with a maximum of 100. Values above 100 are clamped to 100.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def filesystem_resource_op_get_recently_viewed(
    client: FoundryClient,
    limit: typing.Optional[int],
    preview: typing.Optional[bool],
):
    """
    Get the resources most recently viewed by the calling user. If a resource is now inaccessible or has
    been trashed, it will not be included in the response.

    """
    result = client.filesystem.Resource.get_recently_viewed(
        limit=limit,
        preview=preview,
    )
    click.echo(repr(result))


@filesystem_resource.command("markings")
@click.argument("resource_rid", type=str, required=True)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.pass_obj
def filesystem_resource_op_markings(
    client: FoundryClient,
    resource_rid: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    List of Markings directly applied to a resource. The number of Markings on a resource is typically small
    so the `pageSize` and `pageToken` parameters are not required.

    """
    result = client.filesystem.Resource.markings(
        resource_rid=resource_rid,
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@filesystem_resource.command("permanently_delete")
@click.argument("resource_rid", type=str, required=True)
@click.pass_obj
def filesystem_resource_op_permanently_delete(
    client: FoundryClient,
    resource_rid: str,
):
    """
    Permanently delete the given resource from the trash. If the resource is not directly trashed, a
    `ResourceNotTrashed` error will be thrown.

    """
    result = client.filesystem.Resource.permanently_delete(
        resource_rid=resource_rid,
    )
    click.echo(repr(result))


@filesystem_resource.command("remove_markings")
@click.argument("resource_rid", type=str, required=True)
@click.option("--marking_ids", type=str, required=True, help="""""")
@click.pass_obj
def filesystem_resource_op_remove_markings(
    client: FoundryClient,
    resource_rid: str,
    marking_ids: str,
):
    """
    Removes Markings from a resource.
    """
    result = client.filesystem.Resource.remove_markings(
        resource_rid=resource_rid,
        marking_ids=json.loads(marking_ids),
    )
    click.echo(repr(result))


@filesystem_resource.command("restore")
@click.argument("resource_rid", type=str, required=True)
@click.pass_obj
def filesystem_resource_op_restore(
    client: FoundryClient,
    resource_rid: str,
):
    """
    Restore the given resource and any directly trashed ancestors from the trash. If the resource is not
    trashed, this operation will be ignored.

    """
    result = client.filesystem.Resource.restore(
        resource_rid=resource_rid,
    )
    click.echo(repr(result))


@filesystem_resource.group("resource_tag")
def filesystem_resource_resource_tag():
    pass


@filesystem_resource_resource_tag.command("add")
@click.argument("resource_rid", type=str, required=True)
@click.option("--tag_rids", type=str, required=True, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def filesystem_resource_resource_tag_op_add(
    client: FoundryClient,
    resource_rid: str,
    tag_rids: str,
    preview: typing.Optional[bool],
):
    """
    Apply tags to a resource.
    """
    result = client.filesystem.Resource.Tag.add(
        resource_rid=resource_rid,
        tag_rids=json.loads(tag_rids),
        preview=preview,
    )
    click.echo(repr(result))


@filesystem_resource_resource_tag.command("list")
@click.argument("resource_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def filesystem_resource_resource_tag_op_list(
    client: FoundryClient,
    resource_rid: str,
    preview: typing.Optional[bool],
):
    """
    List the tags applied to a resource.

    """
    result = client.filesystem.Resource.Tag.list(
        resource_rid=resource_rid,
        preview=preview,
    )
    click.echo(repr(result))


@filesystem_resource_resource_tag.command("remove")
@click.argument("resource_rid", type=str, required=True)
@click.option("--tag_rids", type=str, required=True, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def filesystem_resource_resource_tag_op_remove(
    client: FoundryClient,
    resource_rid: str,
    tag_rids: str,
    preview: typing.Optional[bool],
):
    """
    Remove tags from a resource.
    """
    result = client.filesystem.Resource.Tag.remove(
        resource_rid=resource_rid,
        tag_rids=json.loads(tag_rids),
        preview=preview,
    )
    click.echo(repr(result))


@filesystem_resource.group("resource_role")
def filesystem_resource_resource_role():
    pass


@filesystem_resource_resource_role.command("add")
@click.argument("resource_rid", type=str, required=True)
@click.option("--roles", type=str, required=True, help="""""")
@click.pass_obj
def filesystem_resource_resource_role_op_add(
    client: FoundryClient,
    resource_rid: str,
    roles: str,
):
    """ """
    result = client.filesystem.Resource.Role.add(
        resource_rid=resource_rid,
        roles=json.loads(roles),
    )
    click.echo(repr(result))


@filesystem_resource_resource_role.command("list")
@click.argument("resource_rid", type=str, required=True)
@click.option(
    "--include_inherited",
    type=bool,
    required=False,
    help="""Whether to include inherited roles on the resource.""",
)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.pass_obj
def filesystem_resource_resource_role_op_list(
    client: FoundryClient,
    resource_rid: str,
    include_inherited: typing.Optional[bool],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    List the roles on a resource.

    """
    result = client.filesystem.Resource.Role.list(
        resource_rid=resource_rid,
        include_inherited=include_inherited,
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@filesystem_resource_resource_role.command("remove")
@click.argument("resource_rid", type=str, required=True)
@click.option("--roles", type=str, required=True, help="""""")
@click.pass_obj
def filesystem_resource_resource_role_op_remove(
    client: FoundryClient,
    resource_rid: str,
    roles: str,
):
    """ """
    result = client.filesystem.Resource.Role.remove(
        resource_rid=resource_rid,
        roles=json.loads(roles),
    )
    click.echo(repr(result))


@filesystem.group("project")
def filesystem_project():
    pass


@filesystem_project.command("add_organizations")
@click.argument("project_rid", type=str, required=True)
@click.option("--organization_rids", type=str, required=True, help="""""")
@click.pass_obj
def filesystem_project_op_add_organizations(
    client: FoundryClient,
    project_rid: str,
    organization_rids: str,
):
    """
    Adds a list of Organizations to a Project.
    """
    result = client.filesystem.Project.add_organizations(
        project_rid=project_rid,
        organization_rids=json.loads(organization_rids),
    )
    click.echo(repr(result))


@filesystem_project.command("create")
@click.option("--default_roles", type=str, required=True, help="""""")
@click.option("--display_name", type=str, required=True, help="""""")
@click.option("--organization_rids", type=str, required=True, help="""""")
@click.option("--role_grants", type=str, required=True, help="""""")
@click.option("--space_rid", type=str, required=True, help="""""")
@click.option("--description", type=str, required=False, help="""""")
@click.option(
    "--resource_level_role_grants_allowed",
    type=bool,
    required=False,
    help="""Whether role grants should be allowed on individual resources within the Project.
When not specified, defaults to true.
""",
)
@click.pass_obj
def filesystem_project_op_create(
    client: FoundryClient,
    default_roles: str,
    display_name: str,
    organization_rids: str,
    role_grants: str,
    space_rid: str,
    description: typing.Optional[str],
    resource_level_role_grants_allowed: typing.Optional[bool],
):
    """
    Creates a new Project.

    Note that third-party applications using this endpoint via OAuth2 cannot be associated with an
    Ontology SDK as this will reduce the scope of operations to only those within specified projects.
    When creating the application, select "No, I won't use an Ontology SDK" on the Resources page.

    """
    result = client.filesystem.Project.create(
        default_roles=json.loads(default_roles),
        display_name=display_name,
        organization_rids=json.loads(organization_rids),
        role_grants=json.loads(role_grants),
        space_rid=space_rid,
        description=description,
        resource_level_role_grants_allowed=resource_level_role_grants_allowed,
    )
    click.echo(repr(result))


@filesystem_project.command("create_from_template")
@click.option("--template_rid", type=str, required=True, help="""""")
@click.option("--variable_values", type=str, required=True, help="""""")
@click.option("--default_roles", type=str, required=False, help="""""")
@click.option("--organization_rids", type=str, required=False, help="""""")
@click.option("--project_description", type=str, required=False, help="""""")
@click.pass_obj
def filesystem_project_op_create_from_template(
    client: FoundryClient,
    template_rid: str,
    variable_values: str,
    default_roles: typing.Optional[str],
    organization_rids: typing.Optional[str],
    project_description: typing.Optional[str],
):
    """
    Creates a project from a project template.
    """
    result = client.filesystem.Project.create_from_template(
        template_rid=template_rid,
        variable_values=json.loads(variable_values),
        default_roles=None if default_roles is None else json.loads(default_roles),
        organization_rids=None if organization_rids is None else json.loads(organization_rids),
        project_description=project_description,
    )
    click.echo(repr(result))


@filesystem_project.command("get")
@click.argument("project_rid", type=str, required=True)
@click.pass_obj
def filesystem_project_op_get(
    client: FoundryClient,
    project_rid: str,
):
    """
    Get the Project with the specified rid.
    """
    result = client.filesystem.Project.get(
        project_rid=project_rid,
    )
    click.echo(repr(result))


@filesystem_project.command("organizations")
@click.argument("project_rid", type=str, required=True)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.pass_obj
def filesystem_project_op_organizations(
    client: FoundryClient,
    project_rid: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    List of Organizations directly applied to a Project. The number of Organizations on a Project is
    typically small so the `pageSize` and `pageToken` parameters are not required.

    """
    result = client.filesystem.Project.organizations(
        project_rid=project_rid,
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@filesystem_project.command("remove_organizations")
@click.argument("project_rid", type=str, required=True)
@click.option("--organization_rids", type=str, required=True, help="""""")
@click.pass_obj
def filesystem_project_op_remove_organizations(
    client: FoundryClient,
    project_rid: str,
    organization_rids: str,
):
    """
    Removes Organizations from a Project.
    """
    result = client.filesystem.Project.remove_organizations(
        project_rid=project_rid,
        organization_rids=json.loads(organization_rids),
    )
    click.echo(repr(result))


@filesystem_project.command("replace")
@click.argument("project_rid", type=str, required=True)
@click.option(
    "--display_name",
    type=str,
    required=True,
    help="""The display name of the Project. Must be unique and cannot contain a /""",
)
@click.option(
    "--description",
    type=str,
    required=False,
    help="""The description associated with the Project.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def filesystem_project_op_replace(
    client: FoundryClient,
    project_rid: str,
    display_name: str,
    description: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Replace the Project with the specified rid.
    """
    result = client.filesystem.Project.replace(
        project_rid=project_rid,
        display_name=display_name,
        description=description,
        preview=preview,
    )
    click.echo(repr(result))


@filesystem_project.group("project_resource_reference")
def filesystem_project_project_resource_reference():
    pass


@filesystem_project_project_resource_reference.command("add")
@click.argument("project_rid", type=str, required=True)
@click.option("--resources", type=str, required=True, help="""""")
@click.pass_obj
def filesystem_project_project_resource_reference_op_add(
    client: FoundryClient,
    project_rid: str,
    resources: str,
):
    """
    Add references to the given project

    """
    result = client.filesystem.Project.Reference.add(
        project_rid=project_rid,
        resources=json.loads(resources),
    )
    click.echo(repr(result))


@filesystem_project_project_resource_reference.command("list")
@click.argument("project_rid", type=str, required=True)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.option(
    "--reference_type",
    type=click.Choice(["EXTERNAL", "FILESYSTEM"]),
    required=False,
    help="""Filter references by type. If not provided, all references are returned.""",
)
@click.pass_obj
def filesystem_project_project_resource_reference_op_list(
    client: FoundryClient,
    project_rid: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    reference_type: typing.Optional[typing.Literal["EXTERNAL", "FILESYSTEM"]],
):
    """
    List all references in the given project

    """
    result = client.filesystem.Project.Reference.list(
        project_rid=project_rid,
        page_size=page_size,
        page_token=page_token,
        reference_type=reference_type,
    )
    click.echo(repr(result))


@filesystem_project_project_resource_reference.command("remove")
@click.argument("project_rid", type=str, required=True)
@click.option(
    "--resources",
    type=str,
    required=True,
    help="""The resource identifiers to remove as references. These may be either filesystem or external resource identifiers.""",
)
@click.pass_obj
def filesystem_project_project_resource_reference_op_remove(
    client: FoundryClient,
    project_rid: str,
    resources: str,
):
    """
    Remove references from the given project

    """
    result = client.filesystem.Project.Reference.remove(
        project_rid=project_rid,
        resources=json.loads(resources),
    )
    click.echo(repr(result))


@filesystem.group("folder")
def filesystem_folder():
    pass


@filesystem_folder.command("children")
@click.argument("folder_rid", type=str, required=True)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.pass_obj
def filesystem_folder_op_children(
    client: FoundryClient,
    folder_rid: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    List all child resources of the Folder.

    This is a paged endpoint. The page size will be limited to 2,000 results per page. If no page size is
    provided, this page size will also be used as the default.

    """
    result = client.filesystem.Folder.children(
        folder_rid=folder_rid,
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@filesystem_folder.command("create")
@click.option("--display_name", type=str, required=True, help="""""")
@click.option(
    "--parent_folder_rid",
    type=str,
    required=True,
    help="""The parent folder Resource Identifier (RID). For Projects, this will be the Space RID and for Spaces,
this value will be the root folder (`ri.compass.main.folder.0`).
""",
)
@click.pass_obj
def filesystem_folder_op_create(
    client: FoundryClient,
    display_name: str,
    parent_folder_rid: str,
):
    """
    Creates a new Folder.
    """
    result = client.filesystem.Folder.create(
        display_name=display_name,
        parent_folder_rid=parent_folder_rid,
    )
    click.echo(repr(result))


@filesystem_folder.command("get")
@click.argument("folder_rid", type=str, required=True)
@click.pass_obj
def filesystem_folder_op_get(
    client: FoundryClient,
    folder_rid: str,
):
    """
    Get the Folder with the specified rid.
    """
    result = client.filesystem.Folder.get(
        folder_rid=folder_rid,
    )
    click.echo(repr(result))


@filesystem_folder.command("get_batch")
@click.argument("body", type=str, required=True)
@click.pass_obj
def filesystem_folder_op_get_batch(
    client: FoundryClient,
    body: str,
):
    """
    Fetches multiple folders in a single request.


    The maximum batch size for this endpoint is 1000.
    """
    result = client.filesystem.Folder.get_batch(
        body=json.loads(body),
    )
    click.echo(repr(result))


@filesystem_folder.command("replace")
@click.argument("folder_rid", type=str, required=True)
@click.option("--display_name", type=str, required=True, help="""""")
@click.option(
    "--parent_folder_rid",
    type=str,
    required=True,
    help="""The parent folder Resource Identifier (RID). For Projects, this will be the Space RID and for Spaces,
this value will be the root folder (`ri.compass.main.folder.0`).
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def filesystem_folder_op_replace(
    client: FoundryClient,
    folder_rid: str,
    display_name: str,
    parent_folder_rid: str,
    preview: typing.Optional[bool],
):
    """
    Replace the Folder with the specified rid.
    """
    result = client.filesystem.Folder.replace(
        folder_rid=folder_rid,
        display_name=display_name,
        parent_folder_rid=parent_folder_rid,
        preview=preview,
    )
    click.echo(repr(result))


@cli.group("functions")
def functions():
    pass


@functions.group("value_type")
def functions_value_type():
    pass


@functions_value_type.command("get")
@click.argument("value_type_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def functions_value_type_op_get(
    client: FoundryClient,
    value_type_rid: str,
    preview: typing.Optional[bool],
):
    """
    Gets a specific value type with the given RID. The latest version is returned.

    """
    result = client.functions.ValueType.get(
        value_type_rid=value_type_rid,
        preview=preview,
    )
    click.echo(repr(result))


@functions_value_type.group("version_id")
def functions_value_type_version_id():
    pass


@functions_value_type_version_id.command("get")
@click.argument("value_type_rid", type=str, required=True)
@click.argument("version_id_version_id", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def functions_value_type_version_id_op_get(
    client: FoundryClient,
    value_type_rid: str,
    version_id_version_id: str,
    preview: typing.Optional[bool],
):
    """
    Gets a specific version of a value type with the given RID and version ID.

    """
    result = client.functions.ValueType.VersionId.get(
        value_type_rid=value_type_rid,
        version_id_version_id=version_id_version_id,
        preview=preview,
    )
    click.echo(repr(result))


@functions.group("query")
def functions_query():
    pass


@functions_query.command("execute")
@click.argument("query_api_name", type=str, required=True)
@click.option("--parameters", type=str, required=True, help="""""")
@click.option("--attribution", type=str, required=False, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to execute the query from. If not specified, the default branch is used.
When provided without `version`, the latest version on this branch is used.
When provided with `version`, the specified version must exist on the branch.
""",
)
@click.option("--include_prerelease", type=bool, required=False, help="""""")
@click.option(
    "--latest_version_resolution",
    type=click.Choice(["PUBLISH_TIME", "SEMANTIC_VERSION"]),
    required=False,
    help="""""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option("--trace_parent", type=str, required=False, help="""""")
@click.option("--trace_state", type=str, required=False, help="""""")
@click.option(
    "--transaction_id",
    type=str,
    required=False,
    help="""The ID of a transaction to read from. Transactions are an experimental feature and not all workflows may be supported.""",
)
@click.option(
    "--version",
    type=str,
    required=False,
    help="""The version of the query to execute. When used with `branch`, the specified version must exist on the branch.
""",
)
@click.pass_obj
def functions_query_op_execute(
    client: FoundryClient,
    query_api_name: str,
    parameters: str,
    attribution: typing.Optional[str],
    branch: typing.Optional[str],
    include_prerelease: typing.Optional[bool],
    latest_version_resolution: typing.Optional[typing.Literal["PUBLISH_TIME", "SEMANTIC_VERSION"]],
    preview: typing.Optional[bool],
    trace_parent: typing.Optional[str],
    trace_state: typing.Optional[str],
    transaction_id: typing.Optional[str],
    version: typing.Optional[str],
):
    """
    Executes a Query and returns the result as a single JSON object. By default, this executes
    the highest semantic version of the query, excluding pre-release versions. To resolve the
    most recently published version instead, including pre-release versions, set
    `latestVersionResolution` to `PUBLISH_TIME`.

    This endpoint executes global (non-ontology-scoped) query functions. For ontology-scoped
    functions, use the equivalent endpoint under
    `/v2/ontologies/{ontology}/queries/{queryApiName}/execute`. For streaming or incremental
    result delivery, use `streamingExecute`.

    Entry-set, object, and interface-object values and object-set inputs are not supported; use `executeAsync`.

    """
    result = client.functions.Query.execute(
        query_api_name=query_api_name,
        parameters=json.loads(parameters),
        attribution=attribution,
        branch=branch,
        include_prerelease=include_prerelease,
        latest_version_resolution=latest_version_resolution,
        preview=preview,
        trace_parent=trace_parent,
        trace_state=trace_state,
        transaction_id=transaction_id,
        version=version,
    )
    click.echo(repr(result))


@functions_query.command("execute_async")
@click.argument("query_api_name", type=str, required=True)
@click.option("--parameters", type=str, required=True, help="""""")
@click.option("--attribution", type=str, required=False, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to execute the query from. If not specified, the default branch is used.
When provided without `version`, the latest version on this branch is used.
When provided with `version`, the specified version must exist on the branch.
""",
)
@click.option("--include_prerelease", type=bool, required=False, help="""""")
@click.option(
    "--latest_version_resolution",
    type=click.Choice(["PUBLISH_TIME", "SEMANTIC_VERSION"]),
    required=False,
    help="""""",
)
@click.option(
    "--ontology",
    type=str,
    required=False,
    help="""Optional ontology identifier (RID or API name).

Used to resolve ontology-bound API names for this request,
including queries, objects, and links.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--scenario_rid",
    type=str,
    required=False,
    help="""The resource identifier of an ontology scenario to execute the query on.
If omitted, no explicit scenario is used.
""",
)
@click.option(
    "--sdk_package_rid", type=str, required=False, help="""The package rid of the generated SDK."""
)
@click.option(
    "--sdk_version", type=str, required=False, help="""The version of the generated SDK."""
)
@click.option("--trace_parent", type=str, required=False, help="""""")
@click.option("--trace_state", type=str, required=False, help="""""")
@click.option(
    "--transaction_id",
    type=str,
    required=False,
    help="""The ID of a transaction to read from. Transactions are an experimental feature and not all workflows may be supported.""",
)
@click.option(
    "--version",
    type=str,
    required=False,
    help="""The version of the query to execute. When used with `branch`, the specified version must exist on the branch.
""",
)
@click.pass_obj
def functions_query_op_execute_async(
    client: FoundryClient,
    query_api_name: str,
    parameters: str,
    attribution: typing.Optional[str],
    branch: typing.Optional[str],
    include_prerelease: typing.Optional[bool],
    latest_version_resolution: typing.Optional[typing.Literal["PUBLISH_TIME", "SEMANTIC_VERSION"]],
    ontology: typing.Optional[str],
    preview: typing.Optional[bool],
    scenario_rid: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
    trace_parent: typing.Optional[str],
    trace_state: typing.Optional[str],
    transaction_id: typing.Optional[str],
    version: typing.Optional[str],
):
    """
    Submits a Query for asynchronous execution. Returns either an execution ID
    for polling, or the complete result if execution finished immediately.

    Use the Execution resource's getResult endpoint to poll for the
    result of a submitted execution.

    """
    result = client.functions.Query.execute_async(
        query_api_name=query_api_name,
        parameters=json.loads(parameters),
        attribution=attribution,
        branch=branch,
        include_prerelease=include_prerelease,
        latest_version_resolution=latest_version_resolution,
        ontology=ontology,
        preview=preview,
        scenario_rid=scenario_rid,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        trace_parent=trace_parent,
        trace_state=trace_state,
        transaction_id=transaction_id,
        version=version,
    )
    click.echo(repr(result))


@functions_query.command("execute_async_v2")
@click.option("--parameters", type=str, required=True, help="""""")
@click.option("--query", type=str, required=True, help="""""")
@click.option("--attribution", type=str, required=False, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to execute the function from. If omitted, the default branch is used.""",
)
@click.option("--include_prerelease", type=bool, required=False, help="""""")
@click.option(
    "--latest_version_resolution",
    type=click.Choice(["PUBLISH_TIME", "SEMANTIC_VERSION"]),
    required=False,
    help="""Controls how the latest version is selected when `version` is omitted.
`PUBLISH_TIME` is available when identifying the function by ontology and query API name on the default branch.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--scenario_rid",
    type=str,
    required=False,
    help="""The resource identifier of an ontology scenario to execute the query on.
If omitted, no explicit scenario is used.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK. Not supported for a function identified by RID.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK. Not supported for a function identified by RID.
""",
)
@click.option("--trace_parent", type=str, required=False, help="""""")
@click.option("--trace_state", type=str, required=False, help="""""")
@click.option(
    "--transaction_id",
    type=str,
    required=False,
    help="""The ID of a transaction to read from. Transactions are an experimental feature and not all workflows may be supported.""",
)
@click.option(
    "--version",
    type=str,
    required=False,
    help="""The exact semantic version to execute, for example `1.2.3` or `1.2.3-rc1`. The version must exist
on the selected branch. If omitted, the default branch selects the highest published semantic version,
excluding prereleases by default. A feature branch selects its highest visible version, including
prereleases. Use `latestVersionResolution` and `includePrerelease` only when `version` is omitted.
""",
)
@click.pass_obj
def functions_query_op_execute_async_v2(
    client: FoundryClient,
    parameters: str,
    query: str,
    attribution: typing.Optional[str],
    branch: typing.Optional[str],
    include_prerelease: typing.Optional[bool],
    latest_version_resolution: typing.Optional[typing.Literal["PUBLISH_TIME", "SEMANTIC_VERSION"]],
    preview: typing.Optional[bool],
    scenario_rid: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
    trace_parent: typing.Optional[str],
    trace_state: typing.Optional[str],
    transaction_id: typing.Optional[str],
    version: typing.Optional[str],
):
    """
    Submits a function for asynchronous execution. Identify the function by its ontology and query API name,
    or by its function RID. A RID can identify a function without a query API name. Returns the result if
    execution finishes immediately, or an execution ID to poll with `Execution.getResult`.

    """
    result = client.functions.Query.execute_async_v2(
        parameters=json.loads(parameters),
        query=json.loads(query),
        attribution=attribution,
        branch=branch,
        include_prerelease=include_prerelease,
        latest_version_resolution=latest_version_resolution,
        preview=preview,
        scenario_rid=scenario_rid,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        trace_parent=trace_parent,
        trace_state=trace_state,
        transaction_id=transaction_id,
        version=version,
    )
    click.echo(repr(result))


@functions_query.command("get")
@click.argument("query_api_name", type=str, required=True)
@click.option("--include_prerelease", type=bool, required=False, help="""""")
@click.option(
    "--latest_version_resolution",
    type=click.Choice(["PUBLISH_TIME", "SEMANTIC_VERSION"]),
    required=False,
    help="""""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option("--version", type=str, required=False, help="""""")
@click.pass_obj
def functions_query_op_get(
    client: FoundryClient,
    query_api_name: str,
    include_prerelease: typing.Optional[bool],
    latest_version_resolution: typing.Optional[typing.Literal["PUBLISH_TIME", "SEMANTIC_VERSION"]],
    preview: typing.Optional[bool],
    version: typing.Optional[str],
):
    """
    Gets a specific query type with the given API name. By default, this returns the highest semantic
    version of the query, excluding pre-release versions. To resolve the most recently published version
    instead, including pre-release versions, set `latestVersionResolution` to `PUBLISH_TIME`.

    """
    result = client.functions.Query.get(
        query_api_name=query_api_name,
        include_prerelease=include_prerelease,
        latest_version_resolution=latest_version_resolution,
        preview=preview,
        version=version,
    )
    click.echo(repr(result))


@functions_query.command("get_by_rid")
@click.option("--rid", type=str, required=True, help="""""")
@click.option(
    "--include_prerelease",
    type=bool,
    required=False,
    help="""When no version is specified and this flag is set to true, the latest version resolution will consider
prerelease versions (e.g., 1.2.3-beta could be returned as the latest). When false, only stable
versions are considered when determining the latest version.

Defaults to false.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option("--version", type=str, required=False, help="""""")
@click.pass_obj
def functions_query_op_get_by_rid(
    client: FoundryClient,
    rid: str,
    include_prerelease: typing.Optional[bool],
    preview: typing.Optional[bool],
    version: typing.Optional[str],
):
    """
    Gets a specific query type with the given RID. By default, this gets the latest version of the query.

    """
    result = client.functions.Query.get_by_rid(
        rid=rid,
        include_prerelease=include_prerelease,
        preview=preview,
        version=version,
    )
    click.echo(repr(result))


@functions_query.command("get_by_rid_batch")
@click.argument("body", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def functions_query_op_get_by_rid_batch(
    client: FoundryClient,
    body: str,
    preview: typing.Optional[bool],
):
    """
    Gets a list of query types by RID in bulk. By default, this gets the latest version of each query.

    Queries are filtered from the response if they don't exist or the requesting token lacks the required
    permissions.

    The maximum batch size for this endpoint is 100.
    """
    result = client.functions.Query.get_by_rid_batch(
        body=json.loads(body),
        preview=preview,
    )
    click.echo(repr(result))


@functions_query.command("streaming_execute")
@click.argument("query_api_name", type=str, required=True)
@click.option("--parameters", type=str, required=True, help="""""")
@click.option("--attribution", type=str, required=False, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to execute the query from. If not specified, the default branch is used.
When provided without `version`, the latest version on this branch is used.
When provided with `version`, the specified version must exist on the branch.
""",
)
@click.option("--include_prerelease", type=bool, required=False, help="""""")
@click.option(
    "--latest_version_resolution",
    type=click.Choice(["PUBLISH_TIME", "SEMANTIC_VERSION"]),
    required=False,
    help="""""",
)
@click.option(
    "--ontology",
    type=str,
    required=False,
    help="""Optional ontology identifier (RID or API name). When provided, executes an ontology-scoped
function. When omitted, executes a global function.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option("--trace_parent", type=str, required=False, help="""""")
@click.option("--trace_state", type=str, required=False, help="""""")
@click.option(
    "--transaction_id",
    type=str,
    required=False,
    help="""The ID of a transaction to read from. Transactions are an experimental feature and not all workflows may be supported.""",
)
@click.option(
    "--version",
    type=str,
    required=False,
    help="""The version of the query to execute. When used with `branch`, the specified version must exist on the branch.
""",
)
@click.pass_obj
def functions_query_op_streaming_execute(
    client: FoundryClient,
    query_api_name: str,
    parameters: str,
    attribution: typing.Optional[str],
    branch: typing.Optional[str],
    include_prerelease: typing.Optional[bool],
    latest_version_resolution: typing.Optional[typing.Literal["PUBLISH_TIME", "SEMANTIC_VERSION"]],
    ontology: typing.Optional[str],
    preview: typing.Optional[bool],
    trace_parent: typing.Optional[str],
    trace_state: typing.Optional[str],
    transaction_id: typing.Optional[str],
    version: typing.Optional[str],
):
    """
    Executes a Query and returns results as a Server-Sent Events (`text/event-stream`) stream.
    By default, this executes the highest semantic version of the query, excluding pre-release
    versions. To resolve the most recently published version instead, including pre-release
    versions, set `latestVersionResolution` to `PUBLISH_TIME`.

    This endpoint supports all Query functions. Each SSE event's `data` field is a JSON-encoded
    `StreamingExecuteQueryResponse` – either a data batch (`type: data`) carrying one or more
    result values, or an error (`type: error`) emitted before stream termination if execution
    fails. Non-streaming functions emit a single data event containing the entire result;
    streaming functions emit a data event per batch as results become available.

    Per the Server-Sent Events specification, each event is terminated by a blank line:

    ```
    data: {"type":"data","value":[{"productId":"SKU-001","price":29.99}]}

    data: {"type":"error","errorCode":"INVALID_ARGUMENT","errorName":"QueryRuntimeError","errorInstanceId":"3f8a9c7b-2e4d-4a1f-9b8c-7d6e5f4a3b2c","errorDescription":"Division by zero","parameters":{}}

    ```

    """
    result = client.functions.Query.streaming_execute(
        query_api_name=query_api_name,
        parameters=json.loads(parameters),
        attribution=attribution,
        branch=branch,
        include_prerelease=include_prerelease,
        latest_version_resolution=latest_version_resolution,
        ontology=ontology,
        preview=preview,
        trace_parent=trace_parent,
        trace_state=trace_state,
        transaction_id=transaction_id,
        version=version,
    )
    click.echo(repr(result))


@functions.group("execution")
def functions_execution():
    pass


@functions_execution.command("cancel")
@click.argument("execution_id", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def functions_execution_op_cancel(
    client: FoundryClient,
    execution_id: str,
    preview: typing.Optional[bool],
):
    """
    Cancel a running async query execution. This endpoint is idempotent.

    """
    result = client.functions.Execution.cancel(
        execution_id=execution_id,
        preview=preview,
    )
    click.echo(repr(result))


@functions_execution.command("get_result")
@click.argument("execution_id", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""Branch supplied when starting execution, used to load ontology metadata for results.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--timeout",
    type=int,
    required=False,
    help="""Maximum time in seconds to hold the connection open while waiting
for execution to complete. Default: 0 (immediate status check).
Values above 280 are clamped to 280.
""",
)
@click.pass_obj
def functions_execution_op_get_result(
    client: FoundryClient,
    execution_id: str,
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
    timeout: typing.Optional[int],
):
    """
    Poll for the result of an async query execution.

    Returns a discriminated union:
    - running: execution is still in progress.
    - succeeded: execution completed successfully with a return value.

    If the execution failed, a service error is thrown. Canceled executions return an
    AsyncQueryCanceled error.

    Use the timeout parameter for long-polling: the server holds the
    connection open for up to the specified number of seconds. If the
    execution completes within that window, the result is returned
    immediately. Otherwise, the running variant is returned.

    """
    result = client.functions.Execution.get_result(
        execution_id=execution_id,
        branch=branch,
        preview=preview,
        timeout=timeout,
    )
    click.echo(repr(result))


@cli.group("geo")
def geo():
    pass


@cli.group("language_models")
def language_models():
    pass


@language_models.group("open_ai_model")
def language_models_open_ai_model():
    pass


@language_models_open_ai_model.command("embeddings")
@click.argument("open_ai_model_model_id", type=str, required=True)
@click.option(
    "--input",
    type=str,
    required=True,
    help="""Input text to embed, encoded as an array of strings. Each input must not exceed the max input 
tokens for the model (8192 tokens for all embedding models).
""",
)
@click.option("--attribution", type=str, required=False, help="""""")
@click.option(
    "--dimensions",
    type=int,
    required=False,
    help="""The number of dimensions the resulting output embeddings should have. 
Only supported in text-embedding-3 and later models.
""",
)
@click.option(
    "--encoding_format",
    type=click.Choice(["FLOAT", "BASE64"]),
    required=False,
    help="""The format to return the embeddings in. Can be either float or base64.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def language_models_open_ai_model_op_embeddings(
    client: FoundryClient,
    open_ai_model_model_id: str,
    input: str,
    attribution: typing.Optional[str],
    dimensions: typing.Optional[int],
    encoding_format: typing.Optional[typing.Literal["FLOAT", "BASE64"]],
    preview: typing.Optional[bool],
):
    """ """
    result = client.language_models.OpenAiModel.embeddings(
        open_ai_model_model_id=open_ai_model_model_id,
        input=json.loads(input),
        attribution=attribution,
        dimensions=dimensions,
        encoding_format=encoding_format,
        preview=preview,
    )
    click.echo(repr(result))


@language_models.group("anthropic_model")
def language_models_anthropic_model():
    pass


@language_models_anthropic_model.command("messages")
@click.argument("anthropic_model_model_id", type=str, required=True)
@click.option(
    "--max_tokens",
    type=int,
    required=True,
    help="""The maximum number of tokens to generate before stopping.""",
)
@click.option(
    "--messages",
    type=str,
    required=True,
    help="""Input messages to the model. This can include a single user-role message or multiple messages with
alternating user and assistant roles.
""",
)
@click.option("--attribution", type=str, required=False, help="""""")
@click.option(
    "--output_config",
    type=str,
    required=False,
    help="""Configuration to control the shape of the model's output""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--stop_sequences",
    type=str,
    required=False,
    help="""Custom text sequences that will cause the model to stop generating.""",
)
@click.option(
    "--system",
    type=str,
    required=False,
    help="""A system prompt is a way of providing context and instructions to Claude, such as specifying a 
particular goal or role. As of now, sending multiple system prompts is not supported.
""",
)
@click.option(
    "--temperature",
    type=float,
    required=False,
    help="""Amount of randomness injected into the response. Ranges from 0.0 to 1.0. Note that even with 
temperature of 0.0, the results will not be fully deterministic. Defaults to 1.0
""",
)
@click.option(
    "--thinking",
    type=str,
    required=False,
    help="""Configuration for enabling Claude's extended thinking.""",
)
@click.option(
    "--tool_choice",
    type=str,
    required=False,
    help="""How the model should use the provided tools.""",
)
@click.option(
    "--tools", type=str, required=False, help="""Definitions of tools that the model may use."""
)
@click.option(
    "--top_k",
    type=int,
    required=False,
    help="""Only sample from the top K options for each subsequent token.""",
)
@click.option(
    "--top_p",
    type=float,
    required=False,
    help="""Use nucleus sampling. You should either alter temperature or top_p, but not both""",
)
@click.pass_obj
def language_models_anthropic_model_op_messages(
    client: FoundryClient,
    anthropic_model_model_id: str,
    max_tokens: int,
    messages: str,
    attribution: typing.Optional[str],
    output_config: typing.Optional[str],
    preview: typing.Optional[bool],
    stop_sequences: typing.Optional[str],
    system: typing.Optional[str],
    temperature: typing.Optional[float],
    thinking: typing.Optional[str],
    tool_choice: typing.Optional[str],
    tools: typing.Optional[str],
    top_k: typing.Optional[int],
    top_p: typing.Optional[float],
):
    """ """
    result = client.language_models.AnthropicModel.messages(
        anthropic_model_model_id=anthropic_model_model_id,
        max_tokens=max_tokens,
        messages=json.loads(messages),
        attribution=attribution,
        output_config=None if output_config is None else json.loads(output_config),
        preview=preview,
        stop_sequences=None if stop_sequences is None else json.loads(stop_sequences),
        system=None if system is None else json.loads(system),
        temperature=temperature,
        thinking=None if thinking is None else json.loads(thinking),
        tool_choice=None if tool_choice is None else json.loads(tool_choice),
        tools=None if tools is None else json.loads(tools),
        top_k=top_k,
        top_p=top_p,
    )
    click.echo(repr(result))


@cli.group("media_sets")
def media_sets():
    pass


@media_sets.group("media_set")
def media_sets_media_set():
    pass


@media_sets_media_set.command("abort")
@click.argument("media_set_rid", type=str, required=True)
@click.argument("transaction_id", type=str, required=True)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def media_sets_media_set_op_abort(
    client: FoundryClient,
    media_set_rid: str,
    transaction_id: str,
    preview: typing.Optional[bool],
):
    """
    Aborts an open transaction. Items uploaded to the media set during this transaction will be deleted.

    """
    result = client.media_sets.MediaSet.abort(
        media_set_rid=media_set_rid,
        transaction_id=transaction_id,
        preview=preview,
    )
    click.echo(repr(result))


@media_sets_media_set.command("calculate")
@click.argument("media_set_rid", type=str, required=True)
@click.argument("media_item_rid", type=str, required=True)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option("--read_token", type=str, required=False, help="""""")
@click.pass_obj
def media_sets_media_set_op_calculate(
    client: FoundryClient,
    media_set_rid: str,
    media_item_rid: str,
    preview: typing.Optional[bool],
    read_token: typing.Optional[str],
):
    """
    Starts calculation of a thumbnail for a given image.

    """
    result = client.media_sets.MediaSet.calculate(
        media_set_rid=media_set_rid,
        media_item_rid=media_item_rid,
        preview=preview,
        read_token=read_token,
    )
    click.echo(repr(result))


@media_sets_media_set.command("clear")
@click.argument("media_set_rid", type=str, required=True)
@click.option(
    "--media_item_path",
    type=str,
    required=True,
    help="""The path of the media item to clear.
""",
)
@click.option(
    "--branch_name",
    type=str,
    required=False,
    help="""Specifies the specific branch by name from which this media item will be cleared. May not be provided if branch rid or view rid are provided.""",
)
@click.option(
    "--branch_rid",
    type=str,
    required=False,
    help="""Specifies the specific branch by rid from which this media item will be cleared. May not be provided if branch name or view rid are provided.""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option(
    "--transaction_id",
    type=str,
    required=False,
    help="""The ID of the transaction associated with this request. Required if this is a transactional media set.
""",
)
@click.option(
    "--view_rid",
    type=str,
    required=False,
    help="""Specifies the specific view by rid from which this media item will be cleared. May not be provided if branch name or branch rid are provided.""",
)
@click.pass_obj
def media_sets_media_set_op_clear(
    client: FoundryClient,
    media_set_rid: str,
    media_item_path: str,
    branch_name: typing.Optional[str],
    branch_rid: typing.Optional[str],
    preview: typing.Optional[bool],
    transaction_id: typing.Optional[str],
    view_rid: typing.Optional[str],
):
    """
    Clears (soft-deletes) the media item at the specified path within a media set, making it and all older
    media items at that path un-retrievable.

    A branch name, branch RID, or view RID may optionally be specified. If none is specified,
    the item will be cleared from the default branch. If more than one is specified, an error is thrown.

    For transactional media sets, a transaction ID must be provided. The deletion will not be
    visible until the transaction is committed.

    """
    result = client.media_sets.MediaSet.clear(
        media_set_rid=media_set_rid,
        media_item_path=media_item_path,
        branch_name=branch_name,
        branch_rid=branch_rid,
        preview=preview,
        transaction_id=transaction_id,
        view_rid=view_rid,
    )
    click.echo(repr(result))


@media_sets_media_set.command("commit")
@click.argument("media_set_rid", type=str, required=True)
@click.argument("transaction_id", type=str, required=True)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def media_sets_media_set_op_commit(
    client: FoundryClient,
    media_set_rid: str,
    transaction_id: str,
    preview: typing.Optional[bool],
):
    """
    Commits an open transaction. On success, items uploaded to the media set during this transaction will become available.

    """
    result = client.media_sets.MediaSet.commit(
        media_set_rid=media_set_rid,
        transaction_id=transaction_id,
        preview=preview,
    )
    click.echo(repr(result))


@media_sets_media_set.command("create")
@click.argument("media_set_rid", type=str, required=True)
@click.option(
    "--branch_name",
    type=str,
    required=False,
    help="""The branch on which to open the transaction. Defaults to `master` for most enrollments.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def media_sets_media_set_op_create(
    client: FoundryClient,
    media_set_rid: str,
    branch_name: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Creates a new transaction. Items uploaded to the media set while this transaction is open will not be reflected until the transaction is committed.

    """
    result = client.media_sets.MediaSet.create(
        media_set_rid=media_set_rid,
        branch_name=branch_name,
        preview=preview,
    )
    click.echo(repr(result))


@media_sets_media_set.command("get")
@click.argument("media_set_rid", type=str, required=True)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def media_sets_media_set_op_get(
    client: FoundryClient,
    media_set_rid: str,
    preview: typing.Optional[bool],
):
    """
    Gets information about the media set.

    """
    result = client.media_sets.MediaSet.get(
        media_set_rid=media_set_rid,
        preview=preview,
    )
    click.echo(repr(result))


@media_sets_media_set.command("get_result")
@click.argument("media_set_rid", type=str, required=True)
@click.argument("media_item_rid", type=str, required=True)
@click.argument("transformation_job_id", type=str, required=True)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option("--token", type=str, required=False, help="""""")
@click.pass_obj
def media_sets_media_set_op_get_result(
    client: FoundryClient,
    media_set_rid: str,
    media_item_rid: str,
    transformation_job_id: str,
    preview: typing.Optional[bool],
    token: typing.Optional[str],
):
    """
    Gets the result of a completed transformation job. Returns the transformed media content as binary data.
    This endpoint will return an error if the transformation job has not completed successfully.

    """
    result = client.media_sets.MediaSet.get_result(
        media_set_rid=media_set_rid,
        media_item_rid=media_item_rid,
        transformation_job_id=transformation_job_id,
        preview=preview,
        token=token,
    )
    click.echo(result)


@media_sets_media_set.command("get_rid_by_path")
@click.argument("media_set_rid", type=str, required=True)
@click.option(
    "--media_item_path",
    type=str,
    required=True,
    help="""The path of the media item.
""",
)
@click.option(
    "--branch_name",
    type=str,
    required=False,
    help="""Specifies the specific branch by name in which to search for this media item. May not be provided if branch rid or view rid are provided.""",
)
@click.option(
    "--branch_rid",
    type=str,
    required=False,
    help="""Specifies the specific branch by rid in which to search for this media item. May not be provided if branch name or view rid are provided.""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option(
    "--view_rid",
    type=str,
    required=False,
    help="""Specifies the specific view by rid in which to search for this media item. May not be provided if branch name or branch rid are provided.""",
)
@click.pass_obj
def media_sets_media_set_op_get_rid_by_path(
    client: FoundryClient,
    media_set_rid: str,
    media_item_path: str,
    branch_name: typing.Optional[str],
    branch_rid: typing.Optional[str],
    preview: typing.Optional[bool],
    view_rid: typing.Optional[str],
):
    """
    Returns the media item RID for the media item with the specified path.

    """
    result = client.media_sets.MediaSet.get_rid_by_path(
        media_set_rid=media_set_rid,
        media_item_path=media_item_path,
        branch_name=branch_name,
        branch_rid=branch_rid,
        preview=preview,
        view_rid=view_rid,
    )
    click.echo(repr(result))


@media_sets_media_set.command("get_status")
@click.argument("media_set_rid", type=str, required=True)
@click.argument("media_item_rid", type=str, required=True)
@click.argument("transformation_job_id", type=str, required=True)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option("--token", type=str, required=False, help="""""")
@click.pass_obj
def media_sets_media_set_op_get_status(
    client: FoundryClient,
    media_set_rid: str,
    media_item_rid: str,
    transformation_job_id: str,
    preview: typing.Optional[bool],
    token: typing.Optional[str],
):
    """
    Gets the status of a transformation job.

    """
    result = client.media_sets.MediaSet.get_status(
        media_set_rid=media_set_rid,
        media_item_rid=media_item_rid,
        transformation_job_id=transformation_job_id,
        preview=preview,
        token=token,
    )
    click.echo(repr(result))


@media_sets_media_set.command("info")
@click.argument("media_set_rid", type=str, required=True)
@click.argument("media_item_rid", type=str, required=True)
@click.option("--read_token", type=str, required=False, help="""""")
@click.pass_obj
def media_sets_media_set_op_info(
    client: FoundryClient,
    media_set_rid: str,
    media_item_rid: str,
    read_token: typing.Optional[str],
):
    """
    Gets information about the media item.

    """
    result = client.media_sets.MediaSet.info(
        media_set_rid=media_set_rid,
        media_item_rid=media_item_rid,
        read_token=read_token,
    )
    click.echo(repr(result))


@media_sets_media_set.command("metadata")
@click.argument("media_set_rid", type=str, required=True)
@click.argument("media_item_rid", type=str, required=True)
@click.option("--read_token", type=str, required=False, help="""""")
@click.pass_obj
def media_sets_media_set_op_metadata(
    client: FoundryClient,
    media_set_rid: str,
    media_item_rid: str,
    read_token: typing.Optional[str],
):
    """
    Gets detailed metadata about the media item, including type-specific information
    such as dimensions for images, duration for audio/video, page count for documents, etc.

    """
    result = client.media_sets.MediaSet.metadata(
        media_set_rid=media_set_rid,
        media_item_rid=media_item_rid,
        read_token=read_token,
    )
    click.echo(repr(result))


@media_sets_media_set.command("read")
@click.argument("media_set_rid", type=str, required=True)
@click.argument("media_item_rid", type=str, required=True)
@click.option("--read_token", type=str, required=False, help="""""")
@click.pass_obj
def media_sets_media_set_op_read(
    client: FoundryClient,
    media_set_rid: str,
    media_item_rid: str,
    read_token: typing.Optional[str],
):
    """
    Gets the content of a media item.

    """
    result = client.media_sets.MediaSet.read(
        media_set_rid=media_set_rid,
        media_item_rid=media_item_rid,
        read_token=read_token,
    )
    click.echo(result)


@media_sets_media_set.command("read_original")
@click.argument("media_set_rid", type=str, required=True)
@click.argument("media_item_rid", type=str, required=True)
@click.option("--read_token", type=str, required=False, help="""""")
@click.pass_obj
def media_sets_media_set_op_read_original(
    client: FoundryClient,
    media_set_rid: str,
    media_item_rid: str,
    read_token: typing.Optional[str],
):
    """
    Gets the content of an original file uploaded to the media item, even if it was transformed on upload due to being an additional input format.

    """
    result = client.media_sets.MediaSet.read_original(
        media_set_rid=media_set_rid,
        media_item_rid=media_item_rid,
        read_token=read_token,
    )
    click.echo(result)


@media_sets_media_set.command("reference")
@click.argument("media_set_rid", type=str, required=True)
@click.argument("media_item_rid", type=str, required=True)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option("--read_token", type=str, required=False, help="""""")
@click.pass_obj
def media_sets_media_set_op_reference(
    client: FoundryClient,
    media_set_rid: str,
    media_item_rid: str,
    preview: typing.Optional[bool],
    read_token: typing.Optional[str],
):
    """
    Gets the [media reference](https://palantir.com/docs/foundry/data-integration/media-sets/#media-references) for this media item.

    """
    result = client.media_sets.MediaSet.reference(
        media_set_rid=media_set_rid,
        media_item_rid=media_item_rid,
        preview=preview,
        read_token=read_token,
    )
    click.echo(repr(result))


@media_sets_media_set.command("register")
@click.argument("media_set_rid", type=str, required=True)
@click.option(
    "--physical_item_name",
    type=str,
    required=True,
    help="""The relative path within the federated media store where the media item exists.""",
)
@click.option(
    "--branch_name",
    type=str,
    required=False,
    help="""Specifies the specific branch by name to which this media item will be registered.""",
)
@click.option("--media_item_path", type=str, required=False, help="""""")
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.""",
)
@click.option(
    "--transaction_id",
    type=str,
    required=False,
    help="""The id of the transaction associated with this request. Required for transactional media sets.""",
)
@click.option(
    "--view_rid",
    type=str,
    required=False,
    help="""Specifies the specific view by rid to which this media item will be registered.""",
)
@click.pass_obj
def media_sets_media_set_op_register(
    client: FoundryClient,
    media_set_rid: str,
    physical_item_name: str,
    branch_name: typing.Optional[str],
    media_item_path: typing.Optional[str],
    preview: typing.Optional[bool],
    transaction_id: typing.Optional[str],
    view_rid: typing.Optional[str],
):
    """
    Registers a media item that currently resides in a federated media store. Registration will validate the item
    against the media set's schema and perform initial metadata extraction.
    This endpoint is only applicable for federated media sets.

    """
    result = client.media_sets.MediaSet.register(
        media_set_rid=media_set_rid,
        physical_item_name=physical_item_name,
        branch_name=branch_name,
        media_item_path=media_item_path,
        preview=preview,
        transaction_id=transaction_id,
        view_rid=view_rid,
    )
    click.echo(repr(result))


@media_sets_media_set.command("retrieve")
@click.argument("media_set_rid", type=str, required=True)
@click.argument("media_item_rid", type=str, required=True)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option("--read_token", type=str, required=False, help="""""")
@click.pass_obj
def media_sets_media_set_op_retrieve(
    client: FoundryClient,
    media_set_rid: str,
    media_item_rid: str,
    preview: typing.Optional[bool],
    read_token: typing.Optional[str],
):
    """
    Retrieves a successfully calculated thumbnail for a given image.

    Thumbnails are 200px wide in the format of `image/webp`

    """
    result = client.media_sets.MediaSet.retrieve(
        media_set_rid=media_set_rid,
        media_item_rid=media_item_rid,
        preview=preview,
        read_token=read_token,
    )
    click.echo(result)


@media_sets_media_set.command("tile")
@click.argument("media_set_rid", type=str, required=True)
@click.argument("media_item_rid", type=str, required=True)
@click.argument("z", type=int, required=True)
@click.argument("x", type=int, required=True)
@click.argument("y", type=int, required=True)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option("--read_token", type=str, required=False, help="""""")
@click.pass_obj
def media_sets_media_set_op_tile(
    client: FoundryClient,
    media_set_rid: str,
    media_item_rid: str,
    z: int,
    x: int,
    y: int,
    preview: typing.Optional[bool],
    read_token: typing.Optional[str],
):
    """
    Gets a PNG map tile for a media item. Only PNG tiles are currently supported.
    Returns `204 No Content` for a blank tile.
    Returns `400 Bad Request` when the tile path or coordinates are invalid or the tile transformation is unavailable.
    Returns `404 Not Found` when the requested media set or media item does not exist.

    """
    result = client.media_sets.MediaSet.tile(
        media_set_rid=media_set_rid,
        media_item_rid=media_item_rid,
        z=z,
        x=x,
        y=y,
        preview=preview,
        read_token=read_token,
    )
    click.echo(repr(result))


@media_sets_media_set.command("tile_json")
@click.argument("media_set_rid", type=str, required=True)
@click.argument("media_item_rid", type=str, required=True)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option("--read_token", type=str, required=False, help="""""")
@click.pass_obj
def media_sets_media_set_op_tile_json(
    client: FoundryClient,
    media_set_rid: str,
    media_item_rid: str,
    preview: typing.Optional[bool],
    read_token: typing.Optional[str],
):
    """
    Gets a TileJSON 3.0.0 document describing the media item's tiles.

    """
    result = client.media_sets.MediaSet.tile_json(
        media_set_rid=media_set_rid,
        media_item_rid=media_item_rid,
        preview=preview,
        read_token=read_token,
    )
    click.echo(result)


@media_sets_media_set.command("transform")
@click.argument("media_set_rid", type=str, required=True)
@click.argument("media_item_rid", type=str, required=True)
@click.option("--transformation", type=str, required=True, help="""""")
@click.option(
    "--attribution",
    type=str,
    required=False,
    help="""Optional resource to attribute LLM calls on behalf of.""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option("--token", type=str, required=False, help="""""")
@click.pass_obj
def media_sets_media_set_op_transform(
    client: FoundryClient,
    media_set_rid: str,
    media_item_rid: str,
    transformation: str,
    attribution: typing.Optional[str],
    preview: typing.Optional[bool],
    token: typing.Optional[str],
):
    """
    Initiates a transformation on a media item. Returns a job ID that can be used to check the status and retrieve
    the result of the transformation.

    Transforming a media item requires that you are able to read the media item, either via `api:mediasets-read` or
    via a `MediaItemReadToken`

    """
    result = client.media_sets.MediaSet.transform(
        media_set_rid=media_set_rid,
        media_item_rid=media_item_rid,
        transformation=json.loads(transformation),
        attribution=attribution,
        preview=preview,
        token=token,
    )
    click.echo(repr(result))


@media_sets_media_set.command("upload")
@click.argument("media_set_rid", type=str, required=True)
@click.argument("body", type=click.File("rb"), required=True)
@click.option(
    "--branch_name",
    type=str,
    required=False,
    help="""Specifies the specific branch by name to which this media item will be uploaded. May not be provided if branch rid or view rid are provided.""",
)
@click.option(
    "--branch_rid",
    type=str,
    required=False,
    help="""Specifies the specific branch by rid to which this media item will be uploaded. May not be provided if branch name or view rid are provided.""",
)
@click.option(
    "--media_item_path",
    type=str,
    required=False,
    help="""An identifier for a media item within a media set. Necessary if the backing media set requires paths.""",
)
@click.option(
    "--media_item_rid",
    type=str,
    required=False,
    help="""An optional RID to use for the media item to create. If omitted, the server will automatically generate a
RID. In most cases, the server-generated RID should be preferred; only specify a custom RID if your
workflow strictly requires deterministic or client-controlled identifiers.
The RID must be in the format of `ri.mio.<instance>.media-item.<UUID>`, where `<instance>` is the same as 
the instance part of the media set RID, and `<UUID>` is a UUID.
An `InvalidMediaItemRid` error will be thrown if the RID is not in the expected format.
A `MediaItemRidAlreadyExists` error will be thrown if the media set already contains a media item with the same RID.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option(
    "--transaction_id",
    type=str,
    required=False,
    help="""The id of the transaction associated with this request.  Required if this is a transactional media set.
""",
)
@click.option(
    "--view_rid",
    type=str,
    required=False,
    help="""Specifies the specific view by rid to which this media item will be uploaded. May not be provided if branch name or branch rid are provided.""",
)
@click.pass_obj
def media_sets_media_set_op_upload(
    client: FoundryClient,
    media_set_rid: str,
    body: io.BufferedReader,
    branch_name: typing.Optional[str],
    branch_rid: typing.Optional[str],
    media_item_path: typing.Optional[str],
    media_item_rid: typing.Optional[str],
    preview: typing.Optional[bool],
    transaction_id: typing.Optional[str],
    view_rid: typing.Optional[str],
):
    """
    Uploads a media item to an existing media set.
    The body of the request must contain the binary content of the file and the `Content-Type` header must be `application/octet-stream`.
    A branch name, or branch rid, or view rid may optionally be specified.  If none is specified, the item will be uploaded to the default branch. If more than one is specified, an error is thrown.

    """
    result = client.media_sets.MediaSet.upload(
        media_set_rid=media_set_rid,
        body=body.read(),
        branch_name=branch_name,
        branch_rid=branch_rid,
        media_item_path=media_item_path,
        media_item_rid=media_item_rid,
        preview=preview,
        transaction_id=transaction_id,
        view_rid=view_rid,
    )
    click.echo(repr(result))


@media_sets_media_set.command("upload_media")
@click.argument("body", type=click.File("rb"), required=True)
@click.option(
    "--filename",
    type=str,
    required=True,
    help="""A user-defined label for a media item within a media set. Required if the backing media set requires paths. 
Uploading multiple files to the same path will result in only the most recent file being associated with the 
path.
""",
)
@click.option(
    "--attribution", type=str, required=False, help="""used for passing through usage attribution"""
)
@click.option(
    "--media_item_rid",
    type=str,
    required=False,
    help="""An optional RID to use for the media item to create. If omitted, the server will automatically generate a
RID. In most cases, the server-generated RID should be preferred; only specify a custom RID if your
workflow strictly requires deterministic or client-controlled identifiers.
The RID must be in the format of `ri.mio.<instance>.media-item.<UUID>`, where `<instance>` is the same as 
the instance part of the media set RID, and `<UUID>` is a UUID.
An `InvalidMediaItemRid` error will be thrown if the RID is not in the expected format.
A `MediaItemRidAlreadyExists` error will be thrown if the media set already contains a media item with the same RID.
""",
)
@click.pass_obj
def media_sets_media_set_op_upload_media(
    client: FoundryClient,
    body: io.BufferedReader,
    filename: str,
    attribution: typing.Optional[str],
    media_item_rid: typing.Optional[str],
):
    """
    Uploads a temporary media item. If the media item isn't persisted within 1 hour, the item will be deleted.

    If multiple resources are attributed to, usage will be attributed to the first one in the list.

    The body of the request must contain the binary content of the file and the `Content-Type` header must be `application/octet-stream`.
    Third-party applications using this endpoint via OAuth2 must request the following operation scopes: `api:ontologies-read api:ontologies-write`.

    """
    result = client.media_sets.MediaSet.upload_media(
        body=body.read(),
        filename=filename,
        attribution=attribution,
        media_item_rid=media_item_rid,
    )
    click.echo(repr(result))


@cli.group("models")
def models():
    pass


@models.group("model_studio_trainer")
def models_model_studio_trainer():
    pass


@models_model_studio_trainer.command("get")
@click.argument("model_studio_trainer_trainer_id", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--version",
    type=str,
    required=False,
    help="""Specific version of the trainer to retrieve. If not specified, returns the latest version.""",
)
@click.pass_obj
def models_model_studio_trainer_op_get(
    client: FoundryClient,
    model_studio_trainer_trainer_id: str,
    preview: typing.Optional[bool],
    version: typing.Optional[str],
):
    """
    Gets details about a specific trainer by its ID and optional version.
    """
    result = client.models.ModelStudioTrainer.get(
        model_studio_trainer_trainer_id=model_studio_trainer_trainer_id,
        preview=preview,
        version=version,
    )
    click.echo(repr(result))


@models_model_studio_trainer.command("list")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_studio_trainer_op_list(
    client: FoundryClient,
    preview: typing.Optional[bool],
):
    """
    Lists all available trainers for Model Studios.
    """
    result = client.models.ModelStudioTrainer.list(
        preview=preview,
    )
    click.echo(repr(result))


@models.group("model_studio_checkpoint")
def models_model_studio_checkpoint():
    pass


@models_model_studio_checkpoint.command("list")
@click.option(
    "--job_rid", type=str, required=True, help="""The jobRid returned by the Model Studio run."""
)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_studio_checkpoint_op_list(
    client: FoundryClient,
    job_rid: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Lists the checkpoints you can view for the specified run, ordered by descending training progress. Omit `pageSize` or set it to `0` to request up to 100 checkpoints. Values above 100 are capped at 100. Negative values return `InvalidPageSize`.

    """
    result = client.models.ModelStudioCheckpoint.list(
        job_rid=job_rid,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
    )
    click.echo(repr(result))


@models.group("model_studio")
def models_model_studio():
    pass


@models_model_studio.command("create")
@click.option("--name", type=str, required=True, help="""The name of the Model Studio.""")
@click.option(
    "--parent_folder_rid",
    type=str,
    required=True,
    help="""The RID of the parent folder where the studio will be created.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_studio_op_create(
    client: FoundryClient,
    name: str,
    parent_folder_rid: str,
    preview: typing.Optional[bool],
):
    """
    Creates a new Model Studio.
    """
    result = client.models.ModelStudio.create(
        name=name,
        parent_folder_rid=parent_folder_rid,
        preview=preview,
    )
    click.echo(repr(result))


@models_model_studio.command("get")
@click.argument("model_studio_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_studio_op_get(
    client: FoundryClient,
    model_studio_rid: str,
    preview: typing.Optional[bool],
):
    """
    Gets details about a Model Studio by its RID.
    """
    result = client.models.ModelStudio.get(
        model_studio_rid=model_studio_rid,
        preview=preview,
    )
    click.echo(repr(result))


@models_model_studio.command("launch")
@click.argument("model_studio_rid", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to launch the run on, specified as either its RID or dataset branch identifier.
The value must identify a global branch. Non-global branch names, including `main` and `master`,
are rejected with `FoundryBranchNotFound`.
If omitted, uses the latest configuration version on the default branch.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--resume_from_checkpoint_rid",
    type=str,
    required=False,
    help="""Resume training from this checkpoint. The checkpoint must belong to the same studio, configuration version, and branch, and the trainer must support resuming. Omit this parameter to start training from scratch.
""",
)
@click.pass_obj
def models_model_studio_op_launch(
    client: FoundryClient,
    model_studio_rid: str,
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
    resume_from_checkpoint_rid: typing.Optional[str],
):
    """
    Launches a new training run for the Model Studio using the latest configuration version.
    """
    result = client.models.ModelStudio.launch(
        model_studio_rid=model_studio_rid,
        branch=branch,
        preview=preview,
        resume_from_checkpoint_rid=resume_from_checkpoint_rid,
    )
    click.echo(repr(result))


@models_model_studio.group("model_studio_config_version")
def models_model_studio_model_studio_config_version():
    pass


@models_model_studio_model_studio_config_version.command("create")
@click.argument("model_studio_rid", type=str, required=True)
@click.option(
    "--name",
    type=str,
    required=True,
    help="""Human readable name of the configuration version and experiment.""",
)
@click.option(
    "--resources",
    type=str,
    required=True,
    help="""The compute resources allocated for training runs.""",
)
@click.option(
    "--trainer_id",
    type=str,
    required=True,
    help="""The identifier of the trainer to use for this configuration.""",
)
@click.option(
    "--worker_config",
    type=str,
    required=True,
    help="""The worker configuration including inputs, outputs, and custom settings.""",
)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to create the configuration version on, specified as either its RID or dataset branch identifier.
The value must identify a global branch. Non-global branch names, including `main` and `master`,
are rejected with `FoundryBranchNotFound`.
If omitted, creates the configuration version on the default branch.
""",
)
@click.option(
    "--changelog",
    type=str,
    required=False,
    help="""Changelog describing changes in this version.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_studio_model_studio_config_version_op_create(
    client: FoundryClient,
    model_studio_rid: str,
    name: str,
    resources: str,
    trainer_id: str,
    worker_config: str,
    branch: typing.Optional[str],
    changelog: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Creates a new Model Studio configuration version.
    """
    result = client.models.ModelStudio.ConfigVersion.create(
        model_studio_rid=model_studio_rid,
        name=name,
        resources=json.loads(resources),
        trainer_id=trainer_id,
        worker_config=json.loads(worker_config),
        branch=branch,
        changelog=changelog,
        preview=preview,
    )
    click.echo(repr(result))


@models_model_studio_model_studio_config_version.command("get")
@click.argument("model_studio_rid", type=str, required=True)
@click.argument("model_studio_config_version_version", type=int, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to get the configuration version from, specified as either its RID or dataset branch identifier.
The value must identify a global branch. Non-global branch names, including `main` and `master`,
are rejected with `FoundryBranchNotFound`.
If omitted, gets the configuration version from the default branch.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_studio_model_studio_config_version_op_get(
    client: FoundryClient,
    model_studio_rid: str,
    model_studio_config_version_version: int,
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Gets a specific Model Studio configuration version.
    """
    result = client.models.ModelStudio.ConfigVersion.get(
        model_studio_rid=model_studio_rid,
        model_studio_config_version_version=model_studio_config_version_version,
        branch=branch,
        preview=preview,
    )
    click.echo(repr(result))


@models_model_studio_model_studio_config_version.command("latest")
@click.argument("model_studio_rid", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to get the latest configuration version from, specified as either its RID or dataset branch identifier.
The value must identify a global branch. Non-global branch names, including `main` and `master`,
are rejected with `FoundryBranchNotFound`.
If omitted, gets the latest configuration version from the default branch.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_studio_model_studio_config_version_op_latest(
    client: FoundryClient,
    model_studio_rid: str,
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Gets the latest configuration version for a Model Studio.
    """
    result = client.models.ModelStudio.ConfigVersion.latest(
        model_studio_rid=model_studio_rid,
        branch=branch,
        preview=preview,
    )
    click.echo(repr(result))


@models_model_studio_model_studio_config_version.command("list")
@click.argument("model_studio_rid", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to list configuration versions from, specified as either its RID or dataset branch identifier.
The value must identify a global branch. Non-global branch names, including `main` and `master`,
are rejected with `FoundryBranchNotFound`.
If omitted, lists configuration versions from the default branch.
""",
)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_studio_model_studio_config_version_op_list(
    client: FoundryClient,
    model_studio_rid: str,
    branch: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Lists all configuration versions for a Model Studio.
    """
    result = client.models.ModelStudio.ConfigVersion.list(
        model_studio_rid=model_studio_rid,
        branch=branch,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
    )
    click.echo(repr(result))


@models_model_studio.group("model_studio_run")
def models_model_studio_model_studio_run():
    pass


@models_model_studio_model_studio_run.command("list")
@click.argument("model_studio_rid", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to list runs from, specified as either its RID or dataset branch identifier.
The value must identify a global branch. Non-global branch names, including `main` and `master`,
are rejected with `FoundryBranchNotFound`.
If omitted, lists runs from the default branch.
""",
)
@click.option(
    "--config_version", type=int, required=False, help="""Filter runs by configuration version."""
)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_studio_model_studio_run_op_list(
    client: FoundryClient,
    model_studio_rid: str,
    branch: typing.Optional[str],
    config_version: typing.Optional[int],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Lists all runs for a Model Studio.
    """
    result = client.models.ModelStudio.Run.list(
        model_studio_rid=model_studio_rid,
        branch=branch,
        config_version=config_version,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
    )
    click.echo(repr(result))


@models.group("model")
def models_model():
    pass


@models_model.command("create")
@click.option("--name", type=str, required=True, help="""""")
@click.option("--parent_folder_rid", type=str, required=True, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_op_create(
    client: FoundryClient,
    name: str,
    parent_folder_rid: str,
    preview: typing.Optional[bool],
):
    """
    Creates a new Model with no versions.
    """
    result = client.models.Model.create(
        name=name,
        parent_folder_rid=parent_folder_rid,
        preview=preview,
    )
    click.echo(repr(result))


@models_model.command("get")
@click.argument("model_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_op_get(
    client: FoundryClient,
    model_rid: str,
    preview: typing.Optional[bool],
):
    """
    Retrieves a Model by its Resource Identifier (RID).
    """
    result = client.models.Model.get(
        model_rid=model_rid,
        preview=preview,
    )
    click.echo(repr(result))


@models_model.command("promote_version")
@click.argument("model_rid", type=str, required=True)
@click.option("--source_model_version_rid", type=str, required=True, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The branch to promote the version to. Defaults to master on most enrollments.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_op_promote_version(
    client: FoundryClient,
    model_rid: str,
    source_model_version_rid: str,
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Promotes an existing Model Version to the target Model. The promoted Model Version will be copied to the target Model as the latest version on the specified branch, but will have a new Model Version RID.

    """
    result = client.models.Model.promote_version(
        model_rid=model_rid,
        source_model_version_rid=source_model_version_rid,
        branch=branch,
        preview=preview,
    )
    click.echo(repr(result))


@models_model.group("model_version")
def models_model_model_version():
    pass


@models_model_model_version.command("create")
@click.argument("model_rid", type=str, required=True)
@click.option("--backing_repositories", type=str, required=True, help="""""")
@click.option("--conda_requirements", type=str, required=True, help="""""")
@click.option("--model_api", type=str, required=True, help="""""")
@click.option("--model_files", type=str, required=True, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_model_version_op_create(
    client: FoundryClient,
    model_rid: str,
    backing_repositories: str,
    conda_requirements: str,
    model_api: str,
    model_files: str,
    preview: typing.Optional[bool],
):
    """
    Creates a new Model Version on an existing model.
    """
    result = client.models.Model.Version.create(
        model_rid=model_rid,
        backing_repositories=json.loads(backing_repositories),
        conda_requirements=json.loads(conda_requirements),
        model_api=json.loads(model_api),
        model_files=json.loads(model_files),
        preview=preview,
    )
    click.echo(repr(result))


@models_model_model_version.command("get")
@click.argument("model_rid", type=str, required=True)
@click.argument("model_version_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_model_version_op_get(
    client: FoundryClient,
    model_rid: str,
    model_version_rid: str,
    preview: typing.Optional[bool],
):
    """
    Retrieves a Model Version by its Resource Identifier (RID).
    """
    result = client.models.Model.Version.get(
        model_rid=model_rid,
        model_version_rid=model_version_rid,
        preview=preview,
    )
    click.echo(repr(result))


@models_model_model_version.command("list")
@click.argument("model_rid", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The branch to list versions from. Defaults to master on most enrollments.
""",
)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_model_version_op_list(
    client: FoundryClient,
    model_rid: str,
    branch: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Lists all Model Versions for a given Model.
    """
    result = client.models.Model.Version.list(
        model_rid=model_rid,
        branch=branch,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
    )
    click.echo(repr(result))


@models_model.group("model_function")
def models_model_model_function():
    pass


@models_model_model_function.command("create")
@click.argument("model_rid", type=str, required=True)
@click.option("--api_name", type=str, required=True, help="""""")
@click.option("--display_name", type=str, required=True, help="""""")
@click.option("--is_row_wise", type=bool, required=True, help="""""")
@click.option("--ontology_binding", type=str, required=False, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_model_function_op_create(
    client: FoundryClient,
    model_rid: str,
    api_name: str,
    display_name: str,
    is_row_wise: bool,
    ontology_binding: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Creates a function for the model. If a function already exists for the model, the existing function is updated.

    """
    result = client.models.Model.Function.create(
        model_rid=model_rid,
        api_name=api_name,
        display_name=display_name,
        is_row_wise=is_row_wise,
        ontology_binding=ontology_binding,
        preview=preview,
    )
    click.echo(repr(result))


@models_model_model_function.command("get")
@click.argument("model_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_model_function_op_get(
    client: FoundryClient,
    model_rid: str,
    preview: typing.Optional[bool],
):
    """
    Gets the function for the model.
    """
    result = client.models.Model.Function.get(
        model_rid=model_rid,
        preview=preview,
    )
    click.echo(repr(result))


@models_model_model_function.command("replace")
@click.argument("model_rid", type=str, required=True)
@click.option("--api_name", type=str, required=True, help="""""")
@click.option("--is_row_wise", type=bool, required=True, help="""""")
@click.option("--ontology_binding", type=str, required=False, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_model_function_op_replace(
    client: FoundryClient,
    model_rid: str,
    api_name: str,
    is_row_wise: bool,
    ontology_binding: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Replaces the function for the model.
    """
    result = client.models.Model.Function.replace(
        model_rid=model_rid,
        api_name=api_name,
        is_row_wise=is_row_wise,
        ontology_binding=ontology_binding,
        preview=preview,
    )
    click.echo(repr(result))


@models_model.group("experiment")
def models_model_experiment():
    pass


@models_model_experiment.command("get")
@click.argument("model_rid", type=str, required=True)
@click.argument("experiment_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_experiment_op_get(
    client: FoundryClient,
    model_rid: str,
    experiment_rid: str,
    preview: typing.Optional[bool],
):
    """
    Retrieve a single experiment with all metadata, parameters, series metadata, and summary metrics.

    """
    result = client.models.Model.Experiment.get(
        model_rid=model_rid,
        experiment_rid=experiment_rid,
        preview=preview,
    )
    click.echo(repr(result))


@models_model_experiment.command("search")
@click.argument("model_rid", type=str, required=True)
@click.option(
    "--order_by",
    type=str,
    required=False,
    help="""The field to sort by. Default is to sort by relevance.""",
)
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""The maximum number of results to return. Default 50, maximum of 100.""",
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""PageToken to identify the next page to retrieve. Leave empty for the first request.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--where",
    type=str,
    required=False,
    help="""Optional search filter for filtering experiments. If not provided, all experiments for the model are returned.""",
)
@click.pass_obj
def models_model_experiment_op_search(
    client: FoundryClient,
    model_rid: str,
    order_by: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
    where: typing.Optional[str],
):
    """
    Search experiments using complex nested queries on experiment metadata, parameters, series,
    and summary metrics. Supports AND/OR/NOT combinations and various predicates.
    Returns a maximum of 100 results per page.

    """
    result = client.models.Model.Experiment.search(
        model_rid=model_rid,
        order_by=None if order_by is None else json.loads(order_by),
        page_size=page_size,
        page_token=page_token,
        preview=preview,
        where=None if where is None else json.loads(where),
    )
    click.echo(repr(result))


@models_model_experiment.group("experiment_artifact_table")
def models_model_experiment_experiment_artifact_table():
    pass


@models_model_experiment_experiment_artifact_table.command("json")
@click.argument("model_rid", type=str, required=True)
@click.argument("experiment_rid", type=str, required=True)
@click.argument("experiment_artifact_table_name", type=str, required=True)
@click.option(
    "--offset",
    type=int,
    required=False,
    help="""Number of rows to skip from the beginning. Defaults to 0.""",
)
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""Maximum number of rows to return. Default is 10, maximum is 100.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_experiment_experiment_artifact_table_op_json(
    client: FoundryClient,
    model_rid: str,
    experiment_rid: str,
    experiment_artifact_table_name: str,
    offset: typing.Optional[int],
    page_size: typing.Optional[int],
    preview: typing.Optional[bool],
):
    """
    Read table data from an experiment artifact as a streamed binary response containing JSON.
    The response body is a JSON array of row objects, where each object maps column names to values.
    Results are paginated by row count with a default page size of 10 and a maximum of 100.

    """
    result = client.models.Model.Experiment.ArtifactTable.json(
        model_rid=model_rid,
        experiment_rid=experiment_rid,
        experiment_artifact_table_name=experiment_artifact_table_name,
        offset=offset,
        page_size=page_size,
        preview=preview,
    )
    click.echo(result)


@models_model_experiment_experiment_artifact_table.command("parquet")
@click.argument("model_rid", type=str, required=True)
@click.argument("experiment_rid", type=str, required=True)
@click.argument("experiment_artifact_table_name", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_experiment_experiment_artifact_table_op_parquet(
    client: FoundryClient,
    model_rid: str,
    experiment_rid: str,
    experiment_artifact_table_name: str,
    preview: typing.Optional[bool],
):
    """
    Read raw table data from experiment artifacts in Parquet format.

    """
    result = client.models.Model.Experiment.ArtifactTable.parquet(
        model_rid=model_rid,
        experiment_rid=experiment_rid,
        experiment_artifact_table_name=experiment_artifact_table_name,
        preview=preview,
    )
    click.echo(result)


@models_model_experiment.group("experiment_series")
def models_model_experiment_experiment_series():
    pass


@models_model_experiment_experiment_series.command("json")
@click.argument("model_rid", type=str, required=True)
@click.argument("experiment_rid", type=str, required=True)
@click.argument("experiment_series_name", type=str, required=True)
@click.option(
    "--offset",
    type=int,
    required=False,
    help="""Number of values to skip from the beginning. Defaults to 0.""",
)
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""Maximum number of values to return per page. Default is 200, maximum is 1000.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_experiment_experiment_series_op_json(
    client: FoundryClient,
    model_rid: str,
    experiment_rid: str,
    experiment_series_name: str,
    offset: typing.Optional[int],
    page_size: typing.Optional[int],
    preview: typing.Optional[bool],
):
    """
    Retrieve raw time-series data for a single series in JSON format.
    Results are paginated with a default page size of 200 and a maximum of 1000.

    """
    result = client.models.Model.Experiment.Series.json(
        model_rid=model_rid,
        experiment_rid=experiment_rid,
        experiment_series_name=experiment_series_name,
        offset=offset,
        page_size=page_size,
        preview=preview,
    )
    click.echo(repr(result))


@models_model_experiment_experiment_series.command("parquet")
@click.argument("model_rid", type=str, required=True)
@click.argument("experiment_rid", type=str, required=True)
@click.argument("experiment_series_name", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_model_experiment_experiment_series_op_parquet(
    client: FoundryClient,
    model_rid: str,
    experiment_rid: str,
    experiment_series_name: str,
    preview: typing.Optional[bool],
):
    """
    Retrieve raw time-series data for a single series as a streamed binary response in Apache Parquet format.

    """
    result = client.models.Model.Experiment.Series.parquet(
        model_rid=model_rid,
        experiment_rid=experiment_rid,
        experiment_series_name=experiment_series_name,
        preview=preview,
    )
    click.echo(result)


@models.group("live_deployment")
def models_live_deployment():
    pass


@models_live_deployment.command("create")
@click.option(
    "--deployment_type",
    type=str,
    required=True,
    help="""The target model source for the live deployment. Determines which model and version selection strategy to use when creating the deployment.
""",
)
@click.option(
    "--runtime_configuration",
    type=str,
    required=True,
    help="""The compute resource configuration for the deployment.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_live_deployment_op_create(
    client: FoundryClient,
    deployment_type: str,
    runtime_configuration: str,
    preview: typing.Optional[bool],
):
    """
    Creates a new live deployment for a model version with the specified runtime configuration. The deployment will begin provisioning compute resources and deploying the target model version.

    """
    result = client.models.LiveDeployment.create(
        deployment_type=json.loads(deployment_type),
        runtime_configuration=json.loads(runtime_configuration),
        preview=preview,
    )
    click.echo(repr(result))


@models_live_deployment.command("disable")
@click.argument("live_deployment_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_live_deployment_op_disable(
    client: FoundryClient,
    live_deployment_rid: str,
    preview: typing.Optional[bool],
):
    """
    Disables the live deployment and removes its running replicas while retaining its model and runtime configuration.

    """
    result = client.models.LiveDeployment.disable(
        live_deployment_rid=live_deployment_rid,
        preview=preview,
    )
    click.echo(repr(result))


@models_live_deployment.command("get")
@click.argument("live_deployment_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_live_deployment_op_get(
    client: FoundryClient,
    live_deployment_rid: str,
    preview: typing.Optional[bool],
):
    """
    Retrieves a live deployment by its Resource Identifier (RID), including its deployed model version and runtime configuration.

    """
    result = client.models.LiveDeployment.get(
        live_deployment_rid=live_deployment_rid,
        preview=preview,
    )
    click.echo(repr(result))


@models_live_deployment.command("list")
@click.option(
    "--model_rid",
    type=str,
    required=True,
    help="""The Resource Identifier (RID) of the Model to list live deployments for.""",
)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""If provided, only return the live deployment associated with this branch.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_live_deployment_op_list(
    client: FoundryClient,
    model_rid: str,
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Lists direct live deployments for the specified Model, optionally filtered by branch. Only direct deployments (those tracking the latest model version on a branch) are returned.

    """
    result = client.models.LiveDeployment.list(
        model_rid=model_rid,
        branch=branch,
        preview=preview,
    )
    click.echo(repr(result))


@models_live_deployment.command("replace")
@click.argument("live_deployment_rid", type=str, required=True)
@click.option(
    "--runtime_configuration",
    type=str,
    required=True,
    help="""The compute resource configuration for the deployment.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_live_deployment_op_replace(
    client: FoundryClient,
    live_deployment_rid: str,
    runtime_configuration: str,
    preview: typing.Optional[bool],
):
    """
    Updates the runtime configuration of the live deployment. The deployment will apply the new configuration to the running replicas.

    """
    result = client.models.LiveDeployment.replace(
        live_deployment_rid=live_deployment_rid,
        runtime_configuration=json.loads(runtime_configuration),
        preview=preview,
    )
    click.echo(repr(result))


@models_live_deployment.command("start")
@click.argument("live_deployment_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def models_live_deployment_op_start(
    client: FoundryClient,
    live_deployment_rid: str,
    preview: typing.Optional[bool],
):
    """
    Starts the live deployment. If the deployment is already starting or running, this operation has no effect.

    """
    result = client.models.LiveDeployment.start(
        live_deployment_rid=live_deployment_rid,
        preview=preview,
    )
    click.echo(repr(result))


@models_live_deployment.command("transform_json")
@click.argument("live_deployment_rid", type=str, required=True)
@click.option(
    "--input",
    type=str,
    required=True,
    help="""The input data for the model inference. The structure should match the model's transform API specification, where each key is an input name and the value is the corresponding input data.
""",
)
@click.option("--attribution", type=str, required=False, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option("--trace_parent", type=str, required=False, help="""""")
@click.option("--trace_state", type=str, required=False, help="""""")
@click.pass_obj
def models_live_deployment_op_transform_json(
    client: FoundryClient,
    live_deployment_rid: str,
    input: str,
    attribution: typing.Optional[str],
    preview: typing.Optional[bool],
    trace_parent: typing.Optional[str],
    trace_state: typing.Optional[str],
):
    """
    Performs inference on the live deployment.

    """
    result = client.models.LiveDeployment.transform_json(
        live_deployment_rid=live_deployment_rid,
        input=json.loads(input),
        attribution=attribution,
        preview=preview,
        trace_parent=trace_parent,
        trace_state=trace_state,
    )
    click.echo(repr(result))


@cli.group("notepad")
def notepad():
    pass


@notepad.group("template")
def notepad_template():
    pass


@notepad_template.command("generate")
@click.argument("template_rid", type=str, required=True)
@click.option(
    "--template_parameters",
    type=str,
    required=True,
    help="""The parameters to apply to the template during generation.
""",
)
@click.option(
    "--template_version",
    type=int,
    required=False,
    help="""The published version of the template to use. If not provided, the latest published version will be used.
""",
)
@click.pass_obj
def notepad_template_op_generate(
    client: FoundryClient,
    template_rid: str,
    template_parameters: str,
    template_version: typing.Optional[int],
):
    """
    Creates a new GenerationJob. The template generation job will produce new document content by applying
    template parameters to an existing template. If the GenerationJob succeeds, the resulting contents can
    be saved as a new Document or exported to a File.

    The user must have the api:notepad-write scope to create GenerationJobs. Once created a GenerationJob
    is only accessible to the user that created it.

    """
    result = client.notepad.Template.generate(
        template_rid=template_rid,
        template_parameters=json.loads(template_parameters),
        template_version=template_version,
    )
    click.echo(repr(result))


@notepad_template.group("generation_job")
def notepad_template_generation_job():
    pass


@notepad_template_generation_job.command("get")
@click.argument("template_rid", type=str, required=True)
@click.argument("generation_job_rid", type=str, required=True)
@click.pass_obj
def notepad_template_generation_job_op_get(
    client: FoundryClient,
    template_rid: str,
    generation_job_rid: str,
):
    """
    Load an existing GenerationJob. This is used to monitor job progress.

    """
    result = client.notepad.Template.GenerationJob.get(
        template_rid=template_rid,
        generation_job_rid=generation_job_rid,
    )
    click.echo(repr(result))


@notepad_template_generation_job.command("save_document")
@click.argument("template_rid", type=str, required=True)
@click.argument("generation_job_rid", type=str, required=True)
@click.option(
    "--parent_folder_rid",
    type=str,
    required=True,
    help="""The parent folder to save the document in.
""",
)
@click.option(
    "--document_name",
    type=str,
    required=False,
    help="""The name of the document to save. If not provided, a name will be generated.
""",
)
@click.pass_obj
def notepad_template_generation_job_op_save_document(
    client: FoundryClient,
    template_rid: str,
    generation_job_rid: str,
    parent_folder_rid: str,
    document_name: typing.Optional[str],
):
    """
    Save generated content as a new notepad document. This is only possible if the GenerationJob succeeded.

    """
    result = client.notepad.Template.GenerationJob.save_document(
        template_rid=template_rid,
        generation_job_rid=generation_job_rid,
        parent_folder_rid=parent_folder_rid,
        document_name=document_name,
    )
    click.echo(repr(result))


@notepad.group("file")
def notepad_file():
    pass


@notepad_file.command("content")
@click.argument("file_rid", type=str, required=True)
@click.pass_obj
def notepad_file_op_content(
    client: FoundryClient,
    file_rid: str,
):
    """
    Download file content.

    """
    result = client.notepad.File.content(
        file_rid=file_rid,
    )
    click.echo(result)


@notepad.group("export_job")
def notepad_export_job():
    pass


@notepad_export_job.command("create")
@click.option("--export_job_source", type=str, required=True, help="""""")
@click.option("--export_job_target", type=str, required=True, help="""""")
@click.pass_obj
def notepad_export_job_op_create(
    client: FoundryClient,
    export_job_source: str,
    export_job_target: str,
):
    """
    Creates a new ExportJob either from an existing Document or using the content generated by a GenerationJob.
    If an ExportJob succeeds, it will produce a File that can be downloaded.

    """
    result = client.notepad.ExportJob.create(
        export_job_source=json.loads(export_job_source),
        export_job_target=json.loads(export_job_target),
    )
    click.echo(repr(result))


@notepad_export_job.command("get")
@click.argument("export_job_rid", type=str, required=True)
@click.pass_obj
def notepad_export_job_op_get(
    client: FoundryClient,
    export_job_rid: str,
):
    """
    Loads an ExportJob. This endpoint is used to monitor job progress.

    """
    result = client.notepad.ExportJob.get(
        export_job_rid=export_job_rid,
    )
    click.echo(repr(result))


@notepad.group("document")
def notepad_document():
    pass


@notepad_document.command("create")
@click.option(
    "--parent_folder_rid",
    type=str,
    required=True,
    help="""The parent folder to create the Document in.""",
)
@click.option(
    "--content",
    type=str,
    required=False,
    help="""The content of the Document. If omitted, the Document is created empty.""",
)
@click.option(
    "--document_name",
    type=str,
    required=False,
    help="""The name of the Document. If not provided, a name will be generated.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def notepad_document_op_create(
    client: FoundryClient,
    parent_folder_rid: str,
    content: typing.Optional[str],
    document_name: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Creates a Document in the specified parent folder, optionally with a name and content.

    """
    result = client.notepad.Document.create(
        parent_folder_rid=parent_folder_rid,
        content=None if content is None else json.loads(content),
        document_name=document_name,
        preview=preview,
    )
    click.echo(repr(result))


@notepad_document.command("get")
@click.argument("document_rid", type=str, required=True)
@click.option(
    "--include_load_token",
    type=bool,
    required=False,
    help="""Whether to include a load token in the response. Only request a load token if you intend to edit the
Document afterwards. Defaults to false.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def notepad_document_op_get(
    client: FoundryClient,
    document_rid: str,
    include_load_token: typing.Optional[bool],
    preview: typing.Optional[bool],
):
    """
    Loads the contents of a Document.

    Elements that this API cannot represent, that cannot be loaded, or that the caller does not have access
    to are returned as "placeholder" elements. Requests made with scoped tokens may return additional
    placeholders.

    Clients should be aware that new Block or Inline subtypes may be added to this endpoint in the future,
    and some elements that are currently returned as placeholders will instead be returned as those new
    subtypes.

    """
    result = client.notepad.Document.get(
        document_rid=document_rid,
        include_load_token=include_load_token,
        preview=preview,
    )
    click.echo(repr(result))


@cli.group("observability")
def observability():
    pass


@observability.group("resource")
def observability_resource():
    pass


@observability_resource.command("list_executions")
@click.argument("resource_rid", type=str, required=True)
@click.option(
    "--end_time",
    type=click.DateTime(),
    required=False,
    help="""Return executions that started before this time (exclusive). Defaults to now.""",
)
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""The maximum number of executions to return per page. Maximum value is 100.
""",
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""A token to retrieve the next page of results from a previous request.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--start_time",
    type=click.DateTime(),
    required=False,
    help="""Return executions that started at or after this time. Defaults to 24 hours ago.""",
)
@click.option(
    "--where", type=str, required=False, help="""Optional filter to narrow the execution results."""
)
@click.pass_obj
def observability_resource_op_list_executions(
    client: FoundryClient,
    resource_rid: str,
    end_time: typing.Optional[datetime],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
    start_time: typing.Optional[datetime],
    where: typing.Optional[str],
):
    """
    List recent executions (function runs, automation runs, etc.) for a given resource.
    Returns execution summaries ordered by most recent first.
    Only completed executions are included in the results.

    If neither `startTime` nor `endTime` is specified, executions from the last 24 hours
    are returned.

    """
    result = client.observability.Resource.list_executions(
        resource_rid=resource_rid,
        end_time=end_time,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
        start_time=start_time,
        where=None if where is None else json.loads(where),
    )
    click.echo(repr(result))


@observability.group("log")
def observability_log():
    pass


@observability_log.command("search")
@click.option(
    "--scope", type=str, required=True, help="""Non-empty resource or project scope to search."""
)
@click.option(
    "--end_time",
    type=click.DateTime(),
    required=False,
    help="""Return log entries emitted before this time (exclusive). Defaults to now.""",
)
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""The maximum number of log entries to return per page. Defaults to 25 and cannot
exceed 25.
""",
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""A token to retrieve the next page of results from a previous request.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--sort_order",
    type=click.Choice(["TIME_ASC", "TIME_DESC"]),
    required=False,
    help="""Sort order for matching logs. Defaults to `TIME_DESC`.""",
)
@click.option(
    "--start_time",
    type=click.DateTime(),
    required=False,
    help="""Return log entries emitted at or after this time. Defaults to 24 hours before
`endTime`.
""",
)
@click.option(
    "--where",
    type=str,
    required=False,
    help="""Optional filter to narrow results. Use `and` to require multiple clauses.
""",
)
@click.pass_obj
def observability_log_op_search(
    client: FoundryClient,
    scope: str,
    end_time: typing.Optional[datetime],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
    sort_order: typing.Optional[typing.Literal["TIME_ASC", "TIME_DESC"]],
    start_time: typing.Optional[datetime],
    where: typing.Optional[str],
):
    """
    Search logs across a non-empty resource or project scope, optionally narrowed by a
    `where` filter. Matching logs are sorted by time; the default sort order is
    `TIME_DESC`. The default and maximum page size is 25.

    If neither `startTime` nor `endTime` is specified, log entries from the last 24
    hours are returned. A search returns at most 250 logs. The response indicates when
    additional matching logs were truncated.

    """
    result = client.observability.Log.search(
        scope=json.loads(scope),
        end_time=end_time,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
        sort_order=sort_order,
        start_time=start_time,
        where=None if where is None else json.loads(where),
    )
    click.echo(repr(result))


@cli.group("ontologies")
def ontologies():
    pass


@ontologies.group("time_series_value_bank_property")
def ontologies_time_series_value_bank_property():
    pass


@ontologies_time_series_value_bank_property.command("get_latest_value")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("primary_key", type=str, required=True)
@click.argument("property_name", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to read from. If not specified, the default branch will be used.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.pass_obj
def ontologies_time_series_value_bank_property_op_get_latest_value(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    primary_key: str,
    property_name: str,
    branch: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
):
    """
    Get the latest value of a property backed by a timeseries. If a specific geotime series integration has both a history and a live integration, we will give precedence to the live integration.

    """
    result = client.ontologies.TimeSeriesValueBankProperty.get_latest_value(
        ontology=ontology,
        object_type=object_type,
        primary_key=primary_key,
        property_name=property_name,
        branch=branch,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    click.echo(repr(result))


@ontologies_time_series_value_bank_property.command("stream_values")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("primary_key", type=str, required=True)
@click.argument("property", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to read from. If not specified, the default branch will be used.
""",
)
@click.option("--range", type=str, required=False, help="""""")
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.pass_obj
def ontologies_time_series_value_bank_property_op_stream_values(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    primary_key: str,
    property: str,
    branch: typing.Optional[str],
    range: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
):
    """
    Stream all of the points of a time series property (this includes geotime series references).

    """
    result = client.ontologies.TimeSeriesValueBankProperty.stream_values(
        ontology=ontology,
        object_type=object_type,
        primary_key=primary_key,
        property=property,
        branch=branch,
        range=None if range is None else json.loads(range),
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    click.echo(result)


@ontologies.group("time_series_property_v2")
def ontologies_time_series_property_v2():
    pass


@ontologies_time_series_property_v2.command("get_first_point")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("primary_key", type=str, required=True)
@click.argument("property", type=str, required=True)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.pass_obj
def ontologies_time_series_property_v2_op_get_first_point(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    primary_key: str,
    property: str,
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
):
    """
    Get the first point of a time series property.

    """
    result = client.ontologies.TimeSeriesPropertyV2.get_first_point(
        ontology=ontology,
        object_type=object_type,
        primary_key=primary_key,
        property=property,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    click.echo(repr(result))


@ontologies_time_series_property_v2.command("get_last_point")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("primary_key", type=str, required=True)
@click.argument("property", type=str, required=True)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.pass_obj
def ontologies_time_series_property_v2_op_get_last_point(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    primary_key: str,
    property: str,
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
):
    """
    Get the last point of a time series property.

    """
    result = client.ontologies.TimeSeriesPropertyV2.get_last_point(
        ontology=ontology,
        object_type=object_type,
        primary_key=primary_key,
        property=property,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    click.echo(repr(result))


@ontologies_time_series_property_v2.command("stream_points")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("primary_key", type=str, required=True)
@click.argument("property", type=str, required=True)
@click.option("--aggregate", type=str, required=False, help="""""")
@click.option(
    "--format",
    type=click.Choice(["JSON", "ARROW"]),
    required=False,
    help="""The output format to serialize the output binary stream in. Default is
JSON. ARROW is more efficient than JSON at streaming a large sized response.
""",
)
@click.option("--range", type=str, required=False, help="""""")
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.pass_obj
def ontologies_time_series_property_v2_op_stream_points(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    primary_key: str,
    property: str,
    aggregate: typing.Optional[str],
    format: typing.Optional[typing.Literal["JSON", "ARROW"]],
    range: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
):
    """
    Stream all of the points of a time series property.

    """
    result = client.ontologies.TimeSeriesPropertyV2.stream_points(
        ontology=ontology,
        object_type=object_type,
        primary_key=primary_key,
        property=property,
        aggregate=None if aggregate is None else json.loads(aggregate),
        format=format,
        range=None if range is None else json.loads(range),
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    click.echo(result)


@ontologies.group("query")
def ontologies_query():
    pass


@ontologies_query.command("execute")
@click.argument("ontology", type=str, required=True)
@click.argument("query_api_name", type=str, required=True)
@click.option("--parameters", type=str, required=True, help="""""")
@click.option(
    "--attribution",
    type=str,
    required=False,
    help="""The Attribution to be used when executing this request.
""",
)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to execute the query from. If not specified, the default branch is used.
Branches are an experimental feature and not all workflows are supported.
When provided without `version`, the latest version on this branch is used, including pre-release versions.
When provided with `version`, the specified version must exist on the branch.
""",
)
@click.option(
    "--scenario_rid",
    type=str,
    required=False,
    help="""The resource identifier of an ontology scenario to execute the query on.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.option(
    "--trace_parent",
    type=str,
    required=False,
    help="""The W3C trace parent header included in the request.
""",
)
@click.option(
    "--trace_state",
    type=str,
    required=False,
    help="""The W3C trace state header included in the request.
""",
)
@click.option(
    "--transaction_id",
    type=str,
    required=False,
    help="""The ID of an Ontology transaction to read from.
Transactions are an experimental feature and all workflows may not be supported.
""",
)
@click.option(
    "--version",
    type=str,
    required=False,
    help="""The semantic version range of the Query to execute. Function execution selects a satisfying version from
this range. If not specified, the version most recently published is used.
""",
)
@click.pass_obj
def ontologies_query_op_execute(
    client: FoundryClient,
    ontology: str,
    query_api_name: str,
    parameters: str,
    attribution: typing.Optional[str],
    branch: typing.Optional[str],
    scenario_rid: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
    trace_parent: typing.Optional[str],
    trace_state: typing.Optional[str],
    transaction_id: typing.Optional[str],
    version: typing.Optional[str],
):
    """
    Executes a Query using the given parameters. By default, the latest version of the Query is executed.
    The latest version is the one that was most recently published, which may be a pre-release version.

    Optional parameters do not need to be supplied.

    """
    result = client.ontologies.Query.execute(
        ontology=ontology,
        query_api_name=query_api_name,
        parameters=json.loads(parameters),
        attribution=attribution,
        branch=branch,
        scenario_rid=scenario_rid,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        trace_parent=trace_parent,
        trace_state=trace_state,
        transaction_id=transaction_id,
        version=version,
    )
    click.echo(repr(result))


@ontologies.group("ontology_value_type")
def ontologies_ontology_value_type():
    pass


@ontologies_ontology_value_type.command("get")
@click.argument("ontology", type=str, required=True)
@click.argument("value_type", type=str, required=True)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_ontology_value_type_op_get(
    client: FoundryClient,
    ontology: str,
    value_type: str,
    preview: typing.Optional[bool],
):
    """
    Gets a specific value type with the given API name.

    """
    result = client.ontologies.OntologyValueType.get(
        ontology=ontology,
        value_type=value_type,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies_ontology_value_type.command("list")
@click.argument("ontology", type=str, required=True)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_ontology_value_type_op_list(
    client: FoundryClient,
    ontology: str,
    preview: typing.Optional[bool],
):
    """
    Lists the latest versions of the value types for the given Ontology.

    """
    result = client.ontologies.OntologyValueType.list(
        ontology=ontology,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies.group("ontology_transaction")
def ontologies_ontology_transaction():
    pass


@ontologies_ontology_transaction.command("post_edits")
@click.argument("ontology", type=str, required=True)
@click.argument("transaction_id", type=str, required=True)
@click.option("--edits", type=str, required=True, help="""""")
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.pass_obj
def ontologies_ontology_transaction_op_post_edits(
    client: FoundryClient,
    ontology: str,
    transaction_id: str,
    edits: str,
    preview: typing.Optional[bool],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
):
    """
    Applies a set of edits to a transaction in order.

    """
    result = client.ontologies.OntologyTransaction.post_edits(
        ontology=ontology,
        transaction_id=transaction_id,
        edits=json.loads(edits),
        preview=preview,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    click.echo(repr(result))


@ontologies.group("ontology_scenario")
def ontologies_ontology_scenario():
    pass


@ontologies_ontology_scenario.command("create_scenario")
@click.argument("ontology", type=str, required=True)
@click.option("--base", type=str, required=False, help="""""")
@click.option(
    "--expire_after",
    type=click.DateTime(),
    required=False,
    help="""The date after which the scenario expires and is automatically cleaned up.
Defaults to 31 days after creation. Must be after creation and no later
than 31 days after creation.
""",
)
@click.pass_obj
def ontologies_ontology_scenario_op_create_scenario(
    client: FoundryClient,
    ontology: str,
    base: typing.Optional[str],
    expire_after: typing.Optional[datetime],
):
    """
    Creates an ontology scenario.

    """
    result = client.ontologies.OntologyScenario.create_scenario(
        ontology=ontology,
        base=None if base is None else json.loads(base),
        expire_after=expire_after,
    )
    click.echo(repr(result))


@ontologies_ontology_scenario.command("list_scenario_conflicting_objects")
@click.argument("ontology", type=str, required=True)
@click.argument("scenario_rid", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""The maximum number of objects to examine when searching for conflicts. This bounds the work performed
per call; it is not a guarantee on the number of conflicting objects returned, which may be smaller.
Each page may be smaller than this value.
""",
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token to use for pagination.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_ontology_scenario_op_list_scenario_conflicting_objects(
    client: FoundryClient,
    ontology: str,
    scenario_rid: str,
    object_type: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Returns the list of objects with edits that conflict with edits to the scenario's base for a specific object
    type. A conflict occurs when an object has been edited both within the scenario and on the scenario's base
    after the scenario was created. Only objects that the user has permission to view are returned.

    Conflict detection takes into account changes that are not reflected in the user-visible object data.
    As a result, this endpoint may report false positives. An object may be returned as conflicting even if
    its data has not actually changed on the scenario's base.

    Each page may be smaller than the requested page size.

    """
    result = client.ontologies.OntologyScenario.list_scenario_conflicting_objects(
        ontology=ontology,
        scenario_rid=scenario_rid,
        object_type=object_type,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies_ontology_scenario.command("list_scenario_edited_entity_types")
@click.argument("ontology", type=str, required=True)
@click.argument("scenario_rid", type=str, required=True)
@click.pass_obj
def ontologies_ontology_scenario_op_list_scenario_edited_entity_types(
    client: FoundryClient,
    ontology: str,
    scenario_rid: str,
):
    """
    Returns the object types and link types that have been modified within a given scenario.

    The response contains the list of object type API names that have been modified, and the list of
    many-to-many link types that have been modified, grouped by their source object type. One-to-many
    link type edits are surfaced as object edits on the object type that owns the foreign key property.

    """
    result = client.ontologies.OntologyScenario.list_scenario_edited_entity_types(
        ontology=ontology,
        scenario_rid=scenario_rid,
    )
    click.echo(repr(result))


@ontologies_ontology_scenario.command("list_scenario_edited_link_types")
@click.argument("ontology", type=str, required=True)
@click.argument("scenario_rid", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_ontology_scenario_op_list_scenario_edited_link_types(
    client: FoundryClient,
    ontology: str,
    scenario_rid: str,
    object_type: str,
    preview: typing.Optional[bool],
):
    """
    Returns the list of outgoing links that have been modified within a given scenario for an object type.

    Note that only many-to-many link type are returned by this endpoint. One-to-many link type edits are
    surfaced as object edits on the object type that owns the foreign key property.

    """
    result = client.ontologies.OntologyScenario.list_scenario_edited_link_types(
        ontology=ontology,
        scenario_rid=scenario_rid,
        object_type=object_type,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies_ontology_scenario.command("list_scenario_edited_links")
@click.argument("ontology", type=str, required=True)
@click.argument("scenario_rid", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("link_type", type=str, required=True)
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""The maximum number of links to return per page.
""",
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token to use for pagination.
""",
)
@click.pass_obj
def ontologies_ontology_scenario_op_list_scenario_edited_links(
    client: FoundryClient,
    ontology: str,
    scenario_rid: str,
    object_type: str,
    link_type: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    Returns the list of edited links within a given scenario for a specific object type and link type, grouped
    by source object. Only works for many-to-many link types. Only links where the user has permission to view
    both objects are returned.

    Each page may be smaller than the requested page size.

    """
    result = client.ontologies.OntologyScenario.list_scenario_edited_links(
        ontology=ontology,
        scenario_rid=scenario_rid,
        object_type=object_type,
        link_type=link_type,
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@ontologies_ontology_scenario.command("list_scenario_edited_object_types")
@click.argument("ontology", type=str, required=True)
@click.argument("scenario_rid", type=str, required=True)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_ontology_scenario_op_list_scenario_edited_object_types(
    client: FoundryClient,
    ontology: str,
    scenario_rid: str,
    preview: typing.Optional[bool],
):
    """
    Returns the list of object type API names that have been modified within a given scenario.

    """
    result = client.ontologies.OntologyScenario.list_scenario_edited_object_types(
        ontology=ontology,
        scenario_rid=scenario_rid,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies_ontology_scenario.command("list_scenario_edited_objects")
@click.argument("ontology", type=str, required=True)
@click.argument("scenario_rid", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""The maximum number of objects to return per page.
""",
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token to use for pagination.
""",
)
@click.pass_obj
def ontologies_ontology_scenario_op_list_scenario_edited_objects(
    client: FoundryClient,
    ontology: str,
    scenario_rid: str,
    object_type: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    Returns the list of objects that have been edited within a given scenario for a specific object type.
    Only objects that the user has permission to view are returned.

    Each page may be smaller than the requested page size.

    """
    result = client.ontologies.OntologyScenario.list_scenario_edited_objects(
        ontology=ontology,
        scenario_rid=scenario_rid,
        object_type=object_type,
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@ontologies_ontology_scenario.command("rebase_scenario")
@click.argument("ontology", type=str, required=True)
@click.argument("scenario_rid", type=str, required=True)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_ontology_scenario_op_rebase_scenario(
    client: FoundryClient,
    ontology: str,
    scenario_rid: str,
    preview: typing.Optional[bool],
):
    """
    Rebases all object types edited within the scenario onto the latest data from the scenario's base.
    Rebasing may also cause other scenarios with edits to the same object types on the same base to observe
    the updated base data. The caller must have permission to edit the scenario.

    """
    result = client.ontologies.OntologyScenario.rebase_scenario(
        ontology=ontology,
        scenario_rid=scenario_rid,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies.group("ontology_object_set")
def ontologies_ontology_object_set():
    pass


@ontologies_ontology_object_set.command("aggregate")
@click.argument("ontology", type=str, required=True)
@click.option("--aggregation", type=str, required=True, help="""""")
@click.option("--group_by", type=str, required=True, help="""""")
@click.option("--object_set", type=str, required=True, help="""""")
@click.option(
    "--accuracy",
    type=click.Choice(["REQUIRE_ACCURATE", "ALLOW_APPROXIMATE"]),
    required=False,
    help="""""",
)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to aggregate the objects from. If not specified, the default branch is used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--execute_in_memory_only",
    type=bool,
    required=False,
    help="""If true, the request fails with an error when it cannot be computed in-memory.
Use this to opt into fast failure on requests that would otherwise require
heavier computation.

Defaults to false.
""",
)
@click.option("--include_compute_usage", type=bool, required=False, help="""""")
@click.option(
    "--scenario_rid",
    type=str,
    required=False,
    help="""The resource identifier of an ontology scenario to aggregate the objects on.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The package version of the generated SDK.
""",
)
@click.option(
    "--trace_parent",
    type=str,
    required=False,
    help="""The W3C trace parent header included in the request.
""",
)
@click.option(
    "--trace_state",
    type=str,
    required=False,
    help="""The W3C trace state header included in the request.
""",
)
@click.option(
    "--transaction_id",
    type=str,
    required=False,
    help="""The ID of an Ontology transaction to read from.
Transactions are an experimental feature and all workflows may not be supported.
""",
)
@click.pass_obj
def ontologies_ontology_object_set_op_aggregate(
    client: FoundryClient,
    ontology: str,
    aggregation: str,
    group_by: str,
    object_set: str,
    accuracy: typing.Optional[typing.Literal["REQUIRE_ACCURATE", "ALLOW_APPROXIMATE"]],
    branch: typing.Optional[str],
    execute_in_memory_only: typing.Optional[bool],
    include_compute_usage: typing.Optional[bool],
    scenario_rid: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
    trace_parent: typing.Optional[str],
    trace_state: typing.Optional[str],
    transaction_id: typing.Optional[str],
):
    """
    Aggregates the ontology objects present in the `ObjectSet` from the provided object set definition.

    """
    result = client.ontologies.OntologyObjectSet.aggregate(
        ontology=ontology,
        aggregation=json.loads(aggregation),
        group_by=json.loads(group_by),
        object_set=json.loads(object_set),
        accuracy=accuracy,
        branch=branch,
        execute_in_memory_only=execute_in_memory_only,
        include_compute_usage=include_compute_usage,
        scenario_rid=scenario_rid,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        trace_parent=trace_parent,
        trace_state=trace_state,
        transaction_id=transaction_id,
    )
    click.echo(repr(result))


@ontologies_ontology_object_set.command("aggregate_nested")
@click.argument("ontology", type=str, required=True)
@click.option("--aggregation", type=str, required=True, help="""""")
@click.option("--object_set", type=str, required=True, help="""""")
@click.option(
    "--accuracy",
    type=click.Choice(["REQUIRE_ACCURATE", "ALLOW_APPROXIMATE"]),
    required=False,
    help="""""",
)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to aggregate the objects from. If not specified, the default branch is used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option("--include_compute_usage", type=bool, required=False, help="""""")
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option(
    "--scenario_rid",
    type=str,
    required=False,
    help="""The resource identifier of an ontology scenario to aggregate the objects on.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The package version of the generated SDK.
""",
)
@click.option(
    "--trace_parent",
    type=str,
    required=False,
    help="""The W3C trace parent header included in the request.
""",
)
@click.option(
    "--trace_state",
    type=str,
    required=False,
    help="""The W3C trace state header included in the request.
""",
)
@click.option(
    "--transaction_id",
    type=str,
    required=False,
    help="""The ID of an Ontology transaction to read from.
Transactions are an experimental feature and all workflows may not be supported.
""",
)
@click.pass_obj
def ontologies_ontology_object_set_op_aggregate_nested(
    client: FoundryClient,
    ontology: str,
    aggregation: str,
    object_set: str,
    accuracy: typing.Optional[typing.Literal["REQUIRE_ACCURATE", "ALLOW_APPROXIMATE"]],
    branch: typing.Optional[str],
    include_compute_usage: typing.Optional[bool],
    preview: typing.Optional[bool],
    scenario_rid: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
    trace_parent: typing.Optional[str],
    trace_state: typing.Optional[str],
    transaction_id: typing.Optional[str],
):
    """
    Aggregates the ontology objects present in the `ObjectSet` from the provided object set definition, using a
    tree of named metrics and sub-aggregations.

    Metrics at the root of the aggregation are computed over the entire object set. Each sub-aggregation divides
    the objects of its parent bucket into buckets, and computes its own metrics and nested sub-aggregations for
    each bucket. Sibling sub-aggregations are computed independently over the same parent bucket. Each
    sub-aggregation can order its buckets by key or by one of its own metrics. The response mirrors the structure
    of the request.

    If a sub-aggregation's `bucketBy` sets `includeNullValues`, objects with a null key are returned in the
    sub-aggregation's `nullValueBucket` rather than in `buckets`.

    By default, the request fails if any sub-aggregation cannot be computed accurately. If `accuracy` is
    `ALLOW_APPROXIMATE`, results may be approximate. Accuracy is reported per sub-aggregation:
    each sub-aggregation result reports its own `accuracy` and `excludedItems`, so callers can tell which
    sub-aggregations are approximate.

    """
    result = client.ontologies.OntologyObjectSet.aggregate_nested(
        ontology=ontology,
        aggregation=json.loads(aggregation),
        object_set=json.loads(object_set),
        accuracy=accuracy,
        branch=branch,
        include_compute_usage=include_compute_usage,
        preview=preview,
        scenario_rid=scenario_rid,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        trace_parent=trace_parent,
        trace_state=trace_state,
        transaction_id=transaction_id,
    )
    click.echo(repr(result))


@ontologies_ontology_object_set.command("create_temporary")
@click.argument("ontology", type=str, required=True)
@click.option("--object_set", type=str, required=True, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to reference. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The package version of the generated SDK.
""",
)
@click.option(
    "--trace_parent",
    type=str,
    required=False,
    help="""The W3C trace parent header included in the request.
""",
)
@click.option(
    "--trace_state",
    type=str,
    required=False,
    help="""The W3C trace state header included in the request.
""",
)
@click.pass_obj
def ontologies_ontology_object_set_op_create_temporary(
    client: FoundryClient,
    ontology: str,
    object_set: str,
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
    trace_parent: typing.Optional[str],
    trace_state: typing.Optional[str],
):
    """
    Creates a temporary `ObjectSet` from the given definition. This `ObjectSet` expires after one hour.

    """
    result = client.ontologies.OntologyObjectSet.create_temporary(
        ontology=ontology,
        object_set=json.loads(object_set),
        branch=branch,
        preview=preview,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        trace_parent=trace_parent,
        trace_state=trace_state,
    )
    click.echo(repr(result))


@ontologies_ontology_object_set.command("get")
@click.argument("ontology", type=str, required=True)
@click.argument("object_set_rid", type=str, required=True)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_ontology_object_set_op_get(
    client: FoundryClient,
    ontology: str,
    object_set_rid: str,
    preview: typing.Optional[bool],
):
    """
    Gets the definition of the `ObjectSet` with the given RID.

    """
    result = client.ontologies.OntologyObjectSet.get(
        ontology=ontology,
        object_set_rid=object_set_rid,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies_ontology_object_set.command("load")
@click.argument("ontology", type=str, required=True)
@click.option("--object_set", type=str, required=True, help="""""")
@click.option("--select", type=str, required=True, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to load the object set from. If not specified, the default branch is used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option("--default_load_level", type=str, required=False, help="""""")
@click.option(
    "--exclude_rid",
    type=bool,
    required=False,
    help="""A flag to exclude the retrieval of the `__rid` property.
Setting this to true may improve performance of this endpoint for object types in OSV2.
""",
)
@click.option(
    "--execute_in_memory_only",
    type=bool,
    required=False,
    help="""If true, the request fails with an error when it cannot be computed in-memory.
Use this to opt into fast failure on requests that would otherwise require
heavier computation.

Defaults to false.
""",
)
@click.option("--include_compute_usage", type=bool, required=False, help="""""")
@click.option(
    "--load_ontology_defined_derived_properties",
    type=bool,
    required=False,
    help="""A flag to load ontology-defined derived properties (OTDPs) in the response. Defaults to false.
Only applies when no explicit property selection (`select`/`selectV2`) is provided; when specific
properties are selected, this flag has no effect and the selected properties are always returned.

This feature is experimental and not yet generally available.
""",
)
@click.option(
    "--load_property_securities",
    type=bool,
    required=False,
    help="""A flag to load the securities for all properties.
Setting this flag to true will return a list of securities in the `propertySecurities` field of the response.
Returned objects will return all properties as Secured Property Values, which provide the property data
as well an index into the `propertySecurities` list.
This feature is experimental and not yet generally available.
""",
)
@click.option("--order_by", type=str, required=False, help="""""")
@click.option("--page_size", type=int, required=False, help="""""")
@click.option("--page_token", type=str, required=False, help="""""")
@click.option("--reference_signing_options", type=str, required=False, help="""""")
@click.option(
    "--scenario_rid",
    type=str,
    required=False,
    help="""The resource identifier of an ontology scenario to load the object set from.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The package version of the generated SDK.
""",
)
@click.option(
    "--select_v2",
    type=str,
    required=False,
    help="""The identifiers of the properties to include in the response. Only selectV2 or select should be populated,
but not both.
""",
)
@click.option(
    "--snapshot",
    type=bool,
    required=False,
    help="""A flag to use snapshot consistency when paging.
Setting this to true will give you a consistent view from before you start paging through the results, ensuring you do not get duplicate or missing items.
Setting this to false will let new results enter as you page, but you may encounter duplicate or missing items.
This defaults to false if not specified, which means you will always get the latest results.
""",
)
@click.option(
    "--trace_parent",
    type=str,
    required=False,
    help="""The W3C trace parent header included in the request.
""",
)
@click.option(
    "--trace_state",
    type=str,
    required=False,
    help="""The W3C trace state header included in the request.
""",
)
@click.option(
    "--transaction_id",
    type=str,
    required=False,
    help="""The ID of an Ontology transaction to read from.
Transactions are an experimental feature and all workflows may not be supported.
""",
)
@click.pass_obj
def ontologies_ontology_object_set_op_load(
    client: FoundryClient,
    ontology: str,
    object_set: str,
    select: str,
    branch: typing.Optional[str],
    default_load_level: typing.Optional[str],
    exclude_rid: typing.Optional[bool],
    execute_in_memory_only: typing.Optional[bool],
    include_compute_usage: typing.Optional[bool],
    load_ontology_defined_derived_properties: typing.Optional[bool],
    load_property_securities: typing.Optional[bool],
    order_by: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    reference_signing_options: typing.Optional[str],
    scenario_rid: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
    select_v2: typing.Optional[str],
    snapshot: typing.Optional[bool],
    trace_parent: typing.Optional[str],
    trace_state: typing.Optional[str],
    transaction_id: typing.Optional[str],
):
    """
    Load the ontology objects present in the `ObjectSet` from the provided object set definition.

    For Object Storage V1 backed objects, this endpoint returns a maximum of 10,000 objects. After 10,000 objects have been returned and if more objects
    are available, attempting to load another page will result in an `ObjectsExceededLimit` error being returned. There is no limit on Object Storage V2 backed objects.

    Note that null value properties will not be returned.

    Vector properties will not be returned unless included in the `select` parameter.

    The `pageSize` parameter is a maximum. A page may contain fewer objects than requested if the
    objects in the page are large enough to reach an internal memory limit; this does not indicate
    that there are no more results. As long as the response contains a `nextPageToken`, the remaining
    objects can be retrieved by requesting subsequent pages.

    """
    result = client.ontologies.OntologyObjectSet.load(
        ontology=ontology,
        object_set=json.loads(object_set),
        select=json.loads(select),
        branch=branch,
        default_load_level=None if default_load_level is None else json.loads(default_load_level),
        exclude_rid=exclude_rid,
        execute_in_memory_only=execute_in_memory_only,
        include_compute_usage=include_compute_usage,
        load_ontology_defined_derived_properties=load_ontology_defined_derived_properties,
        load_property_securities=load_property_securities,
        order_by=None if order_by is None else json.loads(order_by),
        page_size=page_size,
        page_token=page_token,
        reference_signing_options=(
            None if reference_signing_options is None else json.loads(reference_signing_options)
        ),
        scenario_rid=scenario_rid,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        select_v2=None if select_v2 is None else json.loads(select_v2),
        snapshot=snapshot,
        trace_parent=trace_parent,
        trace_state=trace_state,
        transaction_id=transaction_id,
    )
    click.echo(repr(result))


@ontologies_ontology_object_set.command("load_links")
@click.argument("ontology", type=str, required=True)
@click.option("--links", type=str, required=True, help="""""")
@click.option("--object_set", type=str, required=True, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to aggregate the objects from. If not specified, the default branch is used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--execute_in_memory_only",
    type=bool,
    required=False,
    help="""If true, the request fails with an error when it cannot be computed in-memory.
Use this to opt into fast failure on requests that would otherwise require
heavier computation.

Defaults to false.
""",
)
@click.option("--include_compute_usage", type=bool, required=False, help="""""")
@click.option("--page_token", type=str, required=False, help="""""")
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The package version of the generated SDK.
""",
)
@click.option(
    "--trace_parent",
    type=str,
    required=False,
    help="""The W3C trace parent header included in the request.
""",
)
@click.option(
    "--trace_state",
    type=str,
    required=False,
    help="""The W3C trace state header included in the request.
""",
)
@click.pass_obj
def ontologies_ontology_object_set_op_load_links(
    client: FoundryClient,
    ontology: str,
    links: str,
    object_set: str,
    branch: typing.Optional[str],
    execute_in_memory_only: typing.Optional[bool],
    include_compute_usage: typing.Optional[bool],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
    trace_parent: typing.Optional[str],
    trace_state: typing.Optional[str],
):
    """
    Loads the specified links from the defined object set.

    Links are defined as a link type API name and object locators for the source and target objects
    where only the `__primaryKey` and `__apiName` properties are loaded.

    Links are grouped by source object locator; however, the links for a given source object may be
    split over multiple entries with the same source object locator.

    Please keep these limitations in mind:
    - Links returned may be stale. For example, primary keys returned by this endpoint may not exist anymore.
    - This endpoint requests links for 1,000 objects at a time. If, for any page of 1,000 objects, there are more
      than 100,000 links present, results are limited to 100,000 links and should be considered partial.
    - This endpoint does not support OSv1 links and will return an error if links provided are backed by OSv1.
    - This endpoint currently does not support interface object sets or interface links, but support will be added in the near future.

    """
    result = client.ontologies.OntologyObjectSet.load_links(
        ontology=ontology,
        links=json.loads(links),
        object_set=json.loads(object_set),
        branch=branch,
        execute_in_memory_only=execute_in_memory_only,
        include_compute_usage=include_compute_usage,
        page_token=page_token,
        preview=preview,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        trace_parent=trace_parent,
        trace_state=trace_state,
    )
    click.echo(repr(result))


@ontologies_ontology_object_set.command("load_multiple_object_types")
@click.argument("ontology", type=str, required=True)
@click.option("--object_set", type=str, required=True, help="""""")
@click.option("--select", type=str, required=True, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to load the object set for multiple object types. If not specified, the default branch is used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option("--default_load_level", type=str, required=False, help="""""")
@click.option(
    "--exclude_rid",
    type=bool,
    required=False,
    help="""A flag to exclude the retrieval of the `$rid` property.
Setting this to true may improve performance of this endpoint for object types in OSV2.
""",
)
@click.option(
    "--execute_in_memory_only",
    type=bool,
    required=False,
    help="""If true, the request fails with an error when it cannot be computed in-memory.
Use this to opt into fast failure on requests that would otherwise require
heavier computation.

Defaults to false.
""",
)
@click.option("--include_compute_usage", type=bool, required=False, help="""""")
@click.option(
    "--load_ontology_defined_derived_properties",
    type=bool,
    required=False,
    help="""A flag to load ontology-defined derived properties (OTDPs) in the response. Defaults to false.
Only applies when no explicit property selection (`select`/`selectV2`) is provided; when specific
properties are selected, this flag has no effect and the selected properties are always returned.

This flag does not affect interface properties that are implemented by an OTDP on an
object type; those are always returned regardless of this flag.

This feature is experimental and not yet generally available.
""",
)
@click.option(
    "--load_property_securities",
    type=bool,
    required=False,
    help="""A flag to load the securities for all properties.
Setting this flag to true will return a list of securities in the `propertySecurities` field of the response.
Returned objects will return all properties as Secured Property Values, which provide the property data
as well an index into the `propertySecurities` list.
This feature is experimental and not yet generally available.
""",
)
@click.option("--order_by", type=str, required=False, help="""""")
@click.option("--page_size", type=int, required=False, help="""""")
@click.option("--page_token", type=str, required=False, help="""""")
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option("--reference_signing_options", type=str, required=False, help="""""")
@click.option(
    "--scenario_rid",
    type=str,
    required=False,
    help="""The resource identifier of an ontology scenario to load the object set from.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The package version of the generated SDK.
""",
)
@click.option(
    "--select_v2",
    type=str,
    required=False,
    help="""The identifiers of the properties to include in the response. Only selectV2 or select should be populated,
but not both.
""",
)
@click.option(
    "--snapshot",
    type=bool,
    required=False,
    help="""A flag to use snapshot consistency when paging.
Setting this to true will give you a consistent view from before you start paging through the results, ensuring you do not get duplicate or missing items.
Setting this to false will let new results enter as you page, but you may encounter duplicate or missing items.
This defaults to false if not specified, which means you will always get the latest results.
""",
)
@click.option(
    "--trace_parent",
    type=str,
    required=False,
    help="""The W3C trace parent header included in the request.
""",
)
@click.option(
    "--trace_state",
    type=str,
    required=False,
    help="""The W3C trace state header included in the request.
""",
)
@click.option(
    "--transaction_id",
    type=str,
    required=False,
    help="""The ID of an Ontology transaction to read from.
Transactions are an experimental feature and all workflows may not be supported.
""",
)
@click.pass_obj
def ontologies_ontology_object_set_op_load_multiple_object_types(
    client: FoundryClient,
    ontology: str,
    object_set: str,
    select: str,
    branch: typing.Optional[str],
    default_load_level: typing.Optional[str],
    exclude_rid: typing.Optional[bool],
    execute_in_memory_only: typing.Optional[bool],
    include_compute_usage: typing.Optional[bool],
    load_ontology_defined_derived_properties: typing.Optional[bool],
    load_property_securities: typing.Optional[bool],
    order_by: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
    reference_signing_options: typing.Optional[str],
    scenario_rid: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
    select_v2: typing.Optional[str],
    snapshot: typing.Optional[bool],
    trace_parent: typing.Optional[str],
    trace_state: typing.Optional[str],
    transaction_id: typing.Optional[str],
):
    """
    Load the ontology objects present in the `ObjectSet` from the provided object set definition. The resulting
    objects may be scoped to an object type, in which all the selected properties on the object type are returned, or scoped
    to an interface, in which only the object type properties that implement the properties of any interfaces in its
    scope are returned. For objects that are scoped to an interface in the result, a mapping from interface to
    object implementation is returned in order to interpret the objects as the interfaces that they implement.

    For Object Storage V1 backed objects, this endpoint returns a maximum of 10,000 objects. After 10,000 objects have been returned and if more objects
    are available, attempting to load another page will result in an `ObjectsExceededLimit` error being returned. There is no limit on Object Storage V2 backed objects.

    Note that null value properties will not be returned. In addition, property metadata (rid, apiName, and primaryKey)
    will be prefixed with '$' instead of '__' as is the case in `loadObjects`.

    Vector properties will not be returned unless included in the `select` parameter.

    The `pageSize` parameter is a maximum. A page may contain fewer objects than requested if the
    objects in the page are large enough to reach an internal memory limit; this does not indicate
    that there are no more results. As long as the response contains a `nextPageToken`, the remaining
    objects can be retrieved by requesting subsequent pages.

    """
    result = client.ontologies.OntologyObjectSet.load_multiple_object_types(
        ontology=ontology,
        object_set=json.loads(object_set),
        select=json.loads(select),
        branch=branch,
        default_load_level=None if default_load_level is None else json.loads(default_load_level),
        exclude_rid=exclude_rid,
        execute_in_memory_only=execute_in_memory_only,
        include_compute_usage=include_compute_usage,
        load_ontology_defined_derived_properties=load_ontology_defined_derived_properties,
        load_property_securities=load_property_securities,
        order_by=None if order_by is None else json.loads(order_by),
        page_size=page_size,
        page_token=page_token,
        preview=preview,
        reference_signing_options=(
            None if reference_signing_options is None else json.loads(reference_signing_options)
        ),
        scenario_rid=scenario_rid,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        select_v2=None if select_v2 is None else json.loads(select_v2),
        snapshot=snapshot,
        trace_parent=trace_parent,
        trace_state=trace_state,
        transaction_id=transaction_id,
    )
    click.echo(repr(result))


@ontologies_ontology_object_set.command("load_objects_or_interfaces")
@click.argument("ontology", type=str, required=True)
@click.option("--object_set", type=str, required=True, help="""""")
@click.option("--select", type=str, required=True, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to load the objects or interfaces from. If not specified, the default branch is used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option("--default_load_level", type=str, required=False, help="""""")
@click.option(
    "--exclude_rid",
    type=bool,
    required=False,
    help="""A flag to exclude the retrieval of the `$rid` property.
Setting this to true may improve performance of this endpoint for object types in OSV2.
""",
)
@click.option(
    "--execute_in_memory_only",
    type=bool,
    required=False,
    help="""If true, the request fails with an error when it cannot be computed in-memory.
Use this to opt into fast failure on requests that would otherwise require
heavier computation.

Defaults to false.
""",
)
@click.option(
    "--load_ontology_defined_derived_properties",
    type=bool,
    required=False,
    help="""A flag to load ontology-defined derived properties (OTDPs) in the response. Defaults to false.
Only applies when no explicit property selection (`select`/`selectV2`) is provided; when specific
properties are selected, this flag has no effect and the selected properties are always returned.

This flag does not affect interface properties that are implemented by an OTDP on an
object type; those are always returned regardless of this flag.

This feature is experimental and not yet generally available.
""",
)
@click.option("--order_by", type=str, required=False, help="""""")
@click.option("--page_size", type=int, required=False, help="""""")
@click.option("--page_token", type=str, required=False, help="""""")
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option("--reference_signing_options", type=str, required=False, help="""""")
@click.option(
    "--scenario_rid",
    type=str,
    required=False,
    help="""The resource identifier of an ontology scenario to load the objects or interfaces from.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The package version of the generated SDK.
""",
)
@click.option(
    "--select_v2",
    type=str,
    required=False,
    help="""The identifiers of the properties to include in the response. Only selectV2 or select should be populated,
but not both.
""",
)
@click.option(
    "--snapshot",
    type=bool,
    required=False,
    help="""A flag to use snapshot consistency when paging.
Setting this to true will give you a consistent view from before you start paging through the results, ensuring you do not get duplicate or missing items.
Setting this to false will let new results enter as you page, but you may encounter duplicate or missing items.
This defaults to false if not specified, which means you will always get the latest results.
""",
)
@click.option(
    "--trace_parent",
    type=str,
    required=False,
    help="""The W3C trace parent header included in the request.
""",
)
@click.option(
    "--trace_state",
    type=str,
    required=False,
    help="""The W3C trace state header included in the request.
""",
)
@click.option(
    "--transaction_id",
    type=str,
    required=False,
    help="""The ID of an Ontology transaction to read from.
Transactions are an experimental feature and all workflows may not be supported.
""",
)
@click.pass_obj
def ontologies_ontology_object_set_op_load_objects_or_interfaces(
    client: FoundryClient,
    ontology: str,
    object_set: str,
    select: str,
    branch: typing.Optional[str],
    default_load_level: typing.Optional[str],
    exclude_rid: typing.Optional[bool],
    execute_in_memory_only: typing.Optional[bool],
    load_ontology_defined_derived_properties: typing.Optional[bool],
    order_by: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
    reference_signing_options: typing.Optional[str],
    scenario_rid: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
    select_v2: typing.Optional[str],
    snapshot: typing.Optional[bool],
    trace_parent: typing.Optional[str],
    trace_state: typing.Optional[str],
    transaction_id: typing.Optional[str],
):
    """
    Load the ontology objects present in the `ObjectSet` from the provided object set definition. If the requested
    object set contains interfaces and the object can be viewed as an interface, it will contain the properties
    defined by the interface. If not, it will contain the properties defined by its object type. This allows directly
    loading all objects of an interface where all objects are viewed as the interface, for example.

    Note that the result object set cannot contain a mix of objects with "interface" properties and "object type"
    properties. Attempting to load an object set like this will result in an error.

    If an object in the result can be viewed as more than one interface, the request fails with an
    `UnsupportedObjectSet` error. For example, this happens when the object set intersects two interfaces that the
    object implements, or intersects an interface with a saved object set defined over a different interface. To
    load these objects, use `loadObjectsMultipleObjectTypes` instead. It returns each object with its object type
    properties, along with a mapping from each interface's properties to the object type's properties.

    For Object Storage V1 backed objects, this endpoint returns a maximum of 10,000 objects. After 10,000 objects have been returned and if more objects
    are available, attempting to load another page will result in an `ObjectsExceededLimit` error being returned. There is no limit on Object Storage V2 backed objects.

    Note that null value properties will not be returned. In addition, property metadata (rid, apiName, and primaryKey)
    will be prefixed with '$' instead of '__' as is the case in `/loadObjects`.

    Vector properties will not be returned unless included in the `select` parameter.

    The `pageSize` parameter is a maximum. A page may contain fewer objects than requested if the
    objects in the page are large enough to reach an internal memory limit; this does not indicate
    that there are no more results. As long as the response contains a `nextPageToken`, the remaining
    objects can be retrieved by requesting subsequent pages.

    """
    result = client.ontologies.OntologyObjectSet.load_objects_or_interfaces(
        ontology=ontology,
        object_set=json.loads(object_set),
        select=json.loads(select),
        branch=branch,
        default_load_level=None if default_load_level is None else json.loads(default_load_level),
        exclude_rid=exclude_rid,
        execute_in_memory_only=execute_in_memory_only,
        load_ontology_defined_derived_properties=load_ontology_defined_derived_properties,
        order_by=None if order_by is None else json.loads(order_by),
        page_size=page_size,
        page_token=page_token,
        preview=preview,
        reference_signing_options=(
            None if reference_signing_options is None else json.loads(reference_signing_options)
        ),
        scenario_rid=scenario_rid,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        select_v2=None if select_v2 is None else json.loads(select_v2),
        snapshot=snapshot,
        trace_parent=trace_parent,
        trace_state=trace_state,
        transaction_id=transaction_id,
    )
    click.echo(repr(result))


@ontologies.group("ontology_object")
def ontologies_ontology_object():
    pass


@ontologies_ontology_object.command("aggregate")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.option("--aggregation", type=str, required=True, help="""""")
@click.option("--group_by", type=str, required=True, help="""""")
@click.option(
    "--accuracy",
    type=click.Choice(["REQUIRE_ACCURATE", "ALLOW_APPROXIMATE"]),
    required=False,
    help="""""",
)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to aggregate objects from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.option("--where", type=str, required=False, help="""""")
@click.pass_obj
def ontologies_ontology_object_op_aggregate(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    aggregation: str,
    group_by: str,
    accuracy: typing.Optional[typing.Literal["REQUIRE_ACCURATE", "ALLOW_APPROXIMATE"]],
    branch: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
    where: typing.Optional[str],
):
    """
    Perform functions on object fields in the specified ontology and object type.

    """
    result = client.ontologies.OntologyObject.aggregate(
        ontology=ontology,
        object_type=object_type,
        aggregation=json.loads(aggregation),
        group_by=json.loads(group_by),
        accuracy=accuracy,
        branch=branch,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        where=None if where is None else json.loads(where),
    )
    click.echo(repr(result))


@ontologies_ontology_object.command("count")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to count the objects from. If not specified, the default branch is used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The package version of the generated SDK.
""",
)
@click.pass_obj
def ontologies_ontology_object_op_count(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
):
    """
    Returns a count of the objects of the given object type.

    """
    result = client.ontologies.OntologyObject.count(
        ontology=ontology,
        object_type=object_type,
        branch=branch,
        preview=preview,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    click.echo(repr(result))


@ontologies_ontology_object.command("get")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("primary_key", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to get the object from. If not specified, the default branch is used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--exclude_rid",
    type=bool,
    required=False,
    help="""A flag to exclude the retrieval of the `__rid` property. 
Setting this to true may improve performance of this endpoint for object types in OSV2.
""",
)
@click.option(
    "--load_ontology_defined_derived_properties",
    type=bool,
    required=False,
    help="""A flag to load ontology-defined derived properties (OTDPs) in the response. Defaults to false.
Only applies when no explicit property selection is provided; when specific properties are
selected, this flag has no effect and the selected properties are always returned.

This feature is experimental and not yet generally available.
""",
)
@click.option(
    "--scenario_rid",
    type=str,
    required=False,
    help="""The resource identifier of an ontology scenario to read the object from.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.option(
    "--select",
    type=str,
    required=False,
    help="""The properties of the object type that should be included in the response. Omit this parameter to get all
the properties.
""",
)
@click.option(
    "--transaction_id",
    type=str,
    required=False,
    help="""The ID of an Ontology transaction to read from.
Transactions are an experimental feature and all workflows may not be supported.
""",
)
@click.pass_obj
def ontologies_ontology_object_op_get(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    primary_key: str,
    branch: typing.Optional[str],
    exclude_rid: typing.Optional[bool],
    load_ontology_defined_derived_properties: typing.Optional[bool],
    scenario_rid: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
    select: typing.Optional[str],
    transaction_id: typing.Optional[str],
):
    """
    Gets a specific object with the given primary key.

    """
    result = client.ontologies.OntologyObject.get(
        ontology=ontology,
        object_type=object_type,
        primary_key=primary_key,
        branch=branch,
        exclude_rid=exclude_rid,
        load_ontology_defined_derived_properties=load_ontology_defined_derived_properties,
        scenario_rid=scenario_rid,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        select=None if select is None else json.loads(select),
        transaction_id=transaction_id,
    )
    click.echo(repr(result))


@ontologies_ontology_object.command("list")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to list objects from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--exclude_rid",
    type=bool,
    required=False,
    help="""A flag to exclude the retrieval of the `__rid` property. 
Setting this to true may improve performance of this endpoint for object types in OSV2.
""",
)
@click.option(
    "--load_ontology_defined_derived_properties",
    type=bool,
    required=False,
    help="""A flag to load ontology-defined derived properties (OTDPs) in the response. Defaults to false.
Only applies when no explicit property selection is provided; when specific properties are
selected, this flag has no effect and the selected properties are always returned.

This feature is experimental and not yet generally available.
""",
)
@click.option("--order_by", type=str, required=False, help="""""")
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""The desired size of the page to be returned. Defaults to 1,000.
See [page sizes](https://palantir.com/docs/foundry/api/general/overview/paging/#page-sizes) for details.
""",
)
@click.option("--page_token", type=str, required=False, help="""""")
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.option(
    "--select",
    type=str,
    required=False,
    help="""The properties of the object type that should be included in the response. Omit this parameter to get all
the properties.
""",
)
@click.option(
    "--snapshot",
    type=bool,
    required=False,
    help="""A flag to use snapshot consistency when paging.
Setting this to true will give you a consistent view from before you start paging through the results, ensuring you do not get duplicate or missing items.
Setting this to false will let new results enter as you page, but you may encounter duplicate or missing items.
This defaults to false if not specified, which means you will always get the latest results.
""",
)
@click.pass_obj
def ontologies_ontology_object_op_list(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    branch: typing.Optional[str],
    exclude_rid: typing.Optional[bool],
    load_ontology_defined_derived_properties: typing.Optional[bool],
    order_by: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
    select: typing.Optional[str],
    snapshot: typing.Optional[bool],
):
    """
    Lists the objects for the given Ontology and object type.

    Note that this endpoint does not guarantee consistency. Changes to the data could result in missing or
    repeated objects in the response pages.

    For Object Storage V1 backed objects, this endpoint returns a maximum of 10,000 objects. After 10,000 objects have been returned and if more objects
    are available, attempting to load another page will result in an `ObjectsExceededLimit` error being returned. There is no limit on Object Storage V2 backed objects.

    Each page may be smaller or larger than the requested page size. However, it
    is guaranteed that if there are more results available, at least one result will be present
    in the response.

    Note that null value properties will not be returned.

    """
    result = client.ontologies.OntologyObject.list(
        ontology=ontology,
        object_type=object_type,
        branch=branch,
        exclude_rid=exclude_rid,
        load_ontology_defined_derived_properties=load_ontology_defined_derived_properties,
        order_by=order_by,
        page_size=page_size,
        page_token=page_token,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        select=None if select is None else json.loads(select),
        snapshot=snapshot,
    )
    click.echo(repr(result))


@ontologies_ontology_object.command("load_links")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.option("--links", type=str, required=True, help="""""")
@click.option(
    "--primary_keys", type=str, required=True, help="""The primary keys of the source objects."""
)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to load links from. If not specified, the default branch is used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--execute_in_memory_only",
    type=bool,
    required=False,
    help="""If true, the request fails with an error when it cannot be computed in-memory.
Use this to opt into fast failure on requests that would otherwise require
heavier computation.

Defaults to false.
""",
)
@click.option("--include_compute_usage", type=bool, required=False, help="""""")
@click.option("--page_size", type=int, required=False, help="""""")
@click.option("--page_token", type=str, required=False, help="""""")
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option(
    "--trace_parent",
    type=str,
    required=False,
    help="""The W3C trace parent header included in the request.
""",
)
@click.option(
    "--trace_state",
    type=str,
    required=False,
    help="""The W3C trace state header included in the request.
""",
)
@click.pass_obj
def ontologies_ontology_object_op_load_links(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    links: str,
    primary_keys: str,
    branch: typing.Optional[str],
    execute_in_memory_only: typing.Optional[bool],
    include_compute_usage: typing.Optional[bool],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
    trace_parent: typing.Optional[str],
    trace_state: typing.Optional[str],
):
    """
    Loads the specified links from the provided source objects of the given object type.

    Links are defined as a link type API name and object locators for the source and target objects
    where only the `__primaryKey` and `__apiName` properties are loaded.

    Links are grouped by source object locator; however, the links for a given source object may be
    split over multiple entries and pages with the same source object locator.

    To retrieve all links, request subsequent pages until `nextPageToken` is absent. Use the same
    object type, primary keys, link types, and branch with each request. An empty page does not indicate completion.

    Please keep these limitations in mind:
    - Requests must include at least one source primary key and between 1 and 50 link type API names.
      Duplicate primary keys are ignored. A request can include up to 5,000 distinct source objects.
    - Each link type API name must be valid for the source object type.
    - Links returned may be stale. For example, primary keys returned by this endpoint may not exist anymore.
    - Source objects with no links may be omitted. Read all pages before treating a source object's links as complete.
    - Page tokens can expire after a few minutes or when the underlying index changes.
    - This endpoint does not support Object Storage V1 (OSv1) links or interface links.
    - Requests fail if a requested object type or link type is unavailable or the request token does not
      have permission to read it.

    """
    result = client.ontologies.OntologyObject.load_links(
        ontology=ontology,
        object_type=object_type,
        links=json.loads(links),
        primary_keys=json.loads(primary_keys),
        branch=branch,
        execute_in_memory_only=execute_in_memory_only,
        include_compute_usage=include_compute_usage,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
        trace_parent=trace_parent,
        trace_state=trace_state,
    )
    click.echo(repr(result))


@ontologies_ontology_object.command("search")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.option(
    "--select",
    type=str,
    required=True,
    help="""The API names of the object type properties to include in the response.
""",
)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to search objects from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option("--default_load_level", type=str, required=False, help="""""")
@click.option(
    "--exclude_rid",
    type=bool,
    required=False,
    help="""A flag to exclude the retrieval of the `__rid` property.
Setting this to true may improve performance of this endpoint for object types in OSV2.
""",
)
@click.option(
    "--execute_in_memory_only",
    type=bool,
    required=False,
    help="""If true, the request fails with an error when it cannot be computed in-memory.
Use this to opt into fast failure on requests that would otherwise require
heavier computation.

Defaults to false.
""",
)
@click.option(
    "--load_ontology_defined_derived_properties",
    type=bool,
    required=False,
    help="""A flag to load ontology-defined derived properties (OTDPs) in the response. Defaults to false.
Only applies when no explicit property selection is provided; when specific properties are
selected, this flag has no effect and the selected properties are always returned.

This feature is experimental and not yet generally available.
""",
)
@click.option("--order_by", type=str, required=False, help="""""")
@click.option("--page_size", type=int, required=False, help="""""")
@click.option("--page_token", type=str, required=False, help="""""")
@click.option("--reference_signing_options", type=str, required=False, help="""""")
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.option(
    "--select_v2",
    type=str,
    required=False,
    help="""The identifiers of the properties to include in the response. Only selectV2 or select should be populated,
but not both.
""",
)
@click.option(
    "--snapshot",
    type=bool,
    required=False,
    help="""A flag to use snapshot consistency when paging.
Setting this to true will give you a consistent view from before you start paging through the results, ensuring you do not get duplicate or missing items.
Setting this to false will let new results enter as you page, but you may encounter duplicate or missing items.
This defaults to false if not specified, which means you will always get the latest results.
""",
)
@click.option("--where", type=str, required=False, help="""""")
@click.pass_obj
def ontologies_ontology_object_op_search(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    select: str,
    branch: typing.Optional[str],
    default_load_level: typing.Optional[str],
    exclude_rid: typing.Optional[bool],
    execute_in_memory_only: typing.Optional[bool],
    load_ontology_defined_derived_properties: typing.Optional[bool],
    order_by: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    reference_signing_options: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
    select_v2: typing.Optional[str],
    snapshot: typing.Optional[bool],
    where: typing.Optional[str],
):
    """
    Search for objects in the specified ontology and object type. The request body is used
    to filter objects based on the specified query. The supported queries are:

    | Query type                              | Description                                                                                                       | Supported Types                 |
    |-----------------------------------------|-------------------------------------------------------------------------------------------------------------------|---------------------------------|
    | lt                                      | The provided property is less than the provided value.                                                            | number, string, date, timestamp |
    | gt                                      | The provided property is greater than the provided value.                                                         | number, string, date, timestamp |
    | lte                                     | The provided property is less than or equal to the provided value.                                                | number, string, date, timestamp |
    | gte                                     | The provided property is greater than or equal to the provided value.                                             | number, string, date, timestamp |
    | eq                                      | The provided property is exactly equal to the provided value.                                                     | number, string, date, timestamp |
    | isNull                                  | The provided property is (or is not) null.                                                                        | all                             |
    | contains                                | The provided property contains the provided value.                                                                | array                           |
    | not                                     | The sub-query does not match.                                                                                     | N/A (applied on a query)        |
    | and                                     | All the sub-queries match.                                                                                        | N/A (applied on queries)        |
    | or                                      | At least one of the sub-queries match.                                                                            | N/A (applied on queries)        |
    | containsAllTermsInOrderPrefixLastTerm   | The provided property contains all the terms provided in order. The last term can be a partial prefix match.      | string                          |
    | containsAllTermsInOrder                 | The provided property contains the provided term as a substring.                                                  | string                          |
    | containsAnyTerm                         | The provided property contains at least one of the terms separated by whitespace.                                 | string                          |
    | containsAllTerms                        | The provided property contains all the terms separated by whitespace.                                             | string                          |
    | startsWith                              | Deprecated alias for containsAllTermsInOrderPrefixLastTerm.                                                       | string                          |

    Queries can be at most three levels deep. By default, terms are separated by whitespace or punctuation (`?!,:;-[](){}'"~`). Periods (`.`) on their own are ignored.
    Partial terms are not matched by terms filters except where explicitly noted.

    The `pageSize` parameter is a maximum. A page may contain fewer objects than requested if the
    objects in the page are large enough to reach an internal memory limit; this does not indicate
    that there are no more results. As long as the response contains a `nextPageToken`, the remaining
    objects can be retrieved by requesting subsequent pages.

    """
    result = client.ontologies.OntologyObject.search(
        ontology=ontology,
        object_type=object_type,
        select=json.loads(select),
        branch=branch,
        default_load_level=None if default_load_level is None else json.loads(default_load_level),
        exclude_rid=exclude_rid,
        execute_in_memory_only=execute_in_memory_only,
        load_ontology_defined_derived_properties=load_ontology_defined_derived_properties,
        order_by=None if order_by is None else json.loads(order_by),
        page_size=page_size,
        page_token=page_token,
        reference_signing_options=(
            None if reference_signing_options is None else json.loads(reference_signing_options)
        ),
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        select_v2=None if select_v2 is None else json.loads(select_v2),
        snapshot=snapshot,
        where=None if where is None else json.loads(where),
    )
    click.echo(repr(result))


@ontologies.group("ontology_interface")
def ontologies_ontology_interface():
    pass


@ontologies_ontology_interface.command("aggregate")
@click.argument("ontology", type=str, required=True)
@click.argument("interface_type", type=str, required=True)
@click.option("--aggregation", type=str, required=True, help="""""")
@click.option("--group_by", type=str, required=True, help="""""")
@click.option(
    "--accuracy",
    type=click.Choice(["REQUIRE_ACCURATE", "ALLOW_APPROXIMATE"]),
    required=False,
    help="""""",
)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to aggregate objects from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option("--where", type=str, required=False, help="""""")
@click.pass_obj
def ontologies_ontology_interface_op_aggregate(
    client: FoundryClient,
    ontology: str,
    interface_type: str,
    aggregation: str,
    group_by: str,
    accuracy: typing.Optional[typing.Literal["REQUIRE_ACCURATE", "ALLOW_APPROXIMATE"]],
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
    where: typing.Optional[str],
):
    """
    :::callout{theme=warning title=Warning}
    This endpoint will be removed once TS OSDK is updated to use `objectSets/aggregate` with interface object
    sets.
    :::
    Perform functions on object fields in the specified ontology and of the specified interface type. Any
    properties specified in the query must be shared property type API names defined on the interface.

    """
    result = client.ontologies.OntologyInterface.aggregate(
        ontology=ontology,
        interface_type=interface_type,
        aggregation=json.loads(aggregation),
        group_by=json.loads(group_by),
        accuracy=accuracy,
        branch=branch,
        preview=preview,
        where=None if where is None else json.loads(where),
    )
    click.echo(repr(result))


@ontologies_ontology_interface.command("get")
@click.argument("ontology", type=str, required=True)
@click.argument("interface_type", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to load the interface type definition from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.pass_obj
def ontologies_ontology_interface_op_get(
    client: FoundryClient,
    ontology: str,
    interface_type: str,
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
):
    """
    Gets a specific interface type with the given API name.

    """
    result = client.ontologies.OntologyInterface.get(
        ontology=ontology,
        interface_type=interface_type,
        branch=branch,
        preview=preview,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    click.echo(repr(result))


@ontologies_ontology_interface.command("get_outgoing_interface_link_type")
@click.argument("ontology", type=str, required=True)
@click.argument("interface_type", type=str, required=True)
@click.argument("interface_link_type", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to get the outgoing link types for an object type from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_ontology_interface_op_get_outgoing_interface_link_type(
    client: FoundryClient,
    ontology: str,
    interface_type: str,
    interface_link_type: str,
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Get an outgoing interface link type for an interface type.

    """
    result = client.ontologies.OntologyInterface.get_outgoing_interface_link_type(
        ontology=ontology,
        interface_type=interface_type,
        interface_link_type=interface_link_type,
        branch=branch,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies_ontology_interface.command("list")
@click.argument("ontology", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to list the interface types from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""The desired size of the page to be returned. Defaults to 500.
See [page sizes](https://palantir.com/docs/foundry/api/general/overview/paging/#page-sizes) for details.
""",
)
@click.option("--page_token", type=str, required=False, help="""""")
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_ontology_interface_op_list(
    client: FoundryClient,
    ontology: str,
    branch: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Lists the interface types for the given Ontology.

    Each page may be smaller than the requested page size. However, it is guaranteed that if there are more
    results available, at least one result will be present in the response.

    """
    result = client.ontologies.OntologyInterface.list(
        ontology=ontology,
        branch=branch,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies_ontology_interface.command("list_interface_linked_objects")
@click.argument("ontology", type=str, required=True)
@click.argument("interface_type", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("primary_key", type=str, required=True)
@click.argument("interface_link_type", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to get the outgoing link types for an object type from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--exclude_rid",
    type=bool,
    required=False,
    help="""A flag to exclude the retrieval of the `__rid` property. 
Setting this to true may improve performance of this endpoint for object types in OSV2.
""",
)
@click.option(
    "--load_ontology_defined_derived_properties",
    type=bool,
    required=False,
    help="""A flag to load ontology-defined derived properties (OTDPs) in the response. Defaults to false.
Only applies when no explicit property selection is provided; when specific properties are
selected, this flag has no effect and the selected properties are always returned.

This feature is experimental and not yet generally available.
""",
)
@click.option("--order_by", type=str, required=False, help="""""")
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""The desired size of the page to be returned. Defaults to 1,000.
See [page sizes](https://palantir.com/docs/foundry/api/general/overview/paging/#page-sizes) for details.
""",
)
@click.option("--page_token", type=str, required=False, help="""""")
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option(
    "--select",
    type=str,
    required=False,
    help="""The properties of the object type that should be included in the response. Omit this parameter to get all
the properties.
""",
)
@click.option(
    "--snapshot",
    type=bool,
    required=False,
    help="""A flag to use snapshot consistency when paging.
Setting this to true will give you a consistent view from before you start paging through the results, ensuring you do not get duplicate or missing items.
Setting this to false will let new results enter as you page, but you may encounter duplicate or missing items.
This defaults to false if not specified, which means you will always get the latest results.
""",
)
@click.pass_obj
def ontologies_ontology_interface_op_list_interface_linked_objects(
    client: FoundryClient,
    ontology: str,
    interface_type: str,
    object_type: str,
    primary_key: str,
    interface_link_type: str,
    branch: typing.Optional[str],
    exclude_rid: typing.Optional[bool],
    load_ontology_defined_derived_properties: typing.Optional[bool],
    order_by: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
    select: typing.Optional[str],
    snapshot: typing.Optional[bool],
):
    """
    Lists the linked objects for a specific object and the given interface link type.

    Note that this endpoint does not guarantee consistency. Changes to the data could result in missing or
    repeated objects in the response pages.

    For Object Storage V1 backed objects, this endpoint returns a maximum of 10,000 objects. After 10,000 objects have been returned and if more objects
    are available, attempting to load another page will result in an `ObjectsExceededLimit` error being returned. There is no limit on Object Storage V2 backed objects.

    Each page may be smaller or larger than the requested page size. However, it
    is guaranteed that if there are more results available, at least one result will be present
    in the response.

    Note that null value properties will not be returned.

    """
    result = client.ontologies.OntologyInterface.list_interface_linked_objects(
        ontology=ontology,
        interface_type=interface_type,
        object_type=object_type,
        primary_key=primary_key,
        interface_link_type=interface_link_type,
        branch=branch,
        exclude_rid=exclude_rid,
        load_ontology_defined_derived_properties=load_ontology_defined_derived_properties,
        order_by=order_by,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
        select=None if select is None else json.loads(select),
        snapshot=snapshot,
    )
    click.echo(repr(result))


@ontologies_ontology_interface.command("list_objects_for_interface")
@click.argument("ontology", type=str, required=True)
@click.argument("interface_type", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to list objects from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--exclude_rid",
    type=bool,
    required=False,
    help="""A flag to exclude the retrieval of the `__rid` property. 
Setting this to true may improve performance of this endpoint for object types in OSV2.
""",
)
@click.option("--order_by", type=str, required=False, help="""""")
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""The desired size of the page to be returned. Defaults to 1,000.
See [page sizes](https://palantir.com/docs/foundry/api/general/overview/paging/#page-sizes) for details.
""",
)
@click.option("--page_token", type=str, required=False, help="""""")
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option(
    "--select",
    type=str,
    required=False,
    help="""The properties of the interface type that should be included in the response. Omit this parameter to get all
the properties.
""",
)
@click.option(
    "--snapshot",
    type=bool,
    required=False,
    help="""A flag to use snapshot consistency when paging.
Setting this to true will give you a consistent view from before you start paging through the results, ensuring you do not get duplicate or missing items.
Setting this to false will let new results enter as you page, but you may encounter duplicate or missing items.
This defaults to false if not specified, which means you will always get the latest results.
""",
)
@click.pass_obj
def ontologies_ontology_interface_op_list_objects_for_interface(
    client: FoundryClient,
    ontology: str,
    interface_type: str,
    branch: typing.Optional[str],
    exclude_rid: typing.Optional[bool],
    order_by: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
    select: typing.Optional[str],
    snapshot: typing.Optional[bool],
):
    """
    Lists the objects for the given Ontology and interface type.

    Note that this endpoint does not guarantee consistency, unless you use the snapshot flag specified below. Changes to the data could result in missing or
    repeated objects in the response pages.

    For Object Storage V1 backed objects, this endpoint returns a maximum of 10,000 objects. After 10,000 objects have been returned and if more objects
    are available, attempting to load another page will result in an `ObjectsExceededLimit` error being returned. There is no limit on Object Storage V2 backed objects.

    Each page may be smaller or larger than the requested page size. However, it
    is guaranteed that if there are more results available, at least one result will be present
    in the response.

    Note that null value properties will not be returned.

    """
    result = client.ontologies.OntologyInterface.list_objects_for_interface(
        ontology=ontology,
        interface_type=interface_type,
        branch=branch,
        exclude_rid=exclude_rid,
        order_by=order_by,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
        select=None if select is None else json.loads(select),
        snapshot=snapshot,
    )
    click.echo(repr(result))


@ontologies_ontology_interface.command("list_outgoing_interface_link_types")
@click.argument("ontology", type=str, required=True)
@click.argument("interface_type", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to get the outgoing link type from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_ontology_interface_op_list_outgoing_interface_link_types(
    client: FoundryClient,
    ontology: str,
    interface_type: str,
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    List the outgoing interface link types for an interface type.

    """
    result = client.ontologies.OntologyInterface.list_outgoing_interface_link_types(
        ontology=ontology,
        interface_type=interface_type,
        branch=branch,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies_ontology_interface.command("search")
@click.argument("ontology", type=str, required=True)
@click.argument("interface_type", type=str, required=True)
@click.option(
    "--augmented_interface_property_types",
    type=str,
    required=True,
    help="""A map from interface type API name to a list of interface property type API names. For each returned object, 
if the object implements an interface that is a key in the map, then we augment the response for that object 
type with the list of properties specified in the value.
""",
)
@click.option(
    "--augmented_properties",
    type=str,
    required=True,
    help="""A map from object type API name to a list of property type API names. For each returned object, if the 
object’s object type is a key in the map, then we augment the response for that object type with the list 
of properties specified in the value.
""",
)
@click.option(
    "--augmented_shared_property_types",
    type=str,
    required=True,
    help="""A map from interface type API name to a list of shared property type API names. For each returned object, if
the object implements an interface that is a key in the map, then we augment the response for that object 
type with the list of properties specified in the value.
""",
)
@click.option(
    "--other_interface_types",
    type=str,
    required=True,
    help="""A list of interface type API names. Object types must implement all the mentioned interfaces in order to be 
included in the response.
""",
)
@click.option(
    "--selected_interface_property_types",
    type=str,
    required=True,
    help="""A list of interface property type API names of the interface type that should be included in the response. 
Omit this parameter to include all properties of the interface type in the response.
""",
)
@click.option(
    "--selected_object_types",
    type=str,
    required=True,
    help="""A list of object type API names that should be included in the response. If non-empty, object types that are
not mentioned will not be included in the response even if they implement the specified interface. Omit the 
parameter to include all object types.
""",
)
@click.option(
    "--selected_shared_property_types",
    type=str,
    required=True,
    help="""A list of shared property type API names of the interface type that should be included in the response. 
Omit this parameter to include all properties of the interface type in the response.
""",
)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to search objects from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option("--order_by", type=str, required=False, help="""""")
@click.option("--page_size", type=int, required=False, help="""""")
@click.option("--page_token", type=str, required=False, help="""""")
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option("--where", type=str, required=False, help="""""")
@click.pass_obj
def ontologies_ontology_interface_op_search(
    client: FoundryClient,
    ontology: str,
    interface_type: str,
    augmented_interface_property_types: str,
    augmented_properties: str,
    augmented_shared_property_types: str,
    other_interface_types: str,
    selected_interface_property_types: str,
    selected_object_types: str,
    selected_shared_property_types: str,
    branch: typing.Optional[str],
    order_by: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
    where: typing.Optional[str],
):
    """
    :::callout{theme=warning title=Warning}
      This endpoint will be removed once TS OSDK is updated to use `objectSets/loadObjects` with interface object
      sets.
    :::
    Search for objects in the specified ontology and interface type. Any properties specified in the "where" or
    "orderBy" parameters must be shared property type API names defined on the interface. The following search
    queries are supported:

    | Query type                              | Description                                                                                                       | Supported Types                 |
    |-----------------------------------------|-------------------------------------------------------------------------------------------------------------------|---------------------------------|
    | lt                                      | The provided property is less than the provided value.                                                            | number, string, date, timestamp |
    | gt                                      | The provided property is greater than the provided value.                                                         | number, string, date, timestamp |
    | lte                                     | The provided property is less than or equal to the provided value.                                                | number, string, date, timestamp |
    | gte                                     | The provided property is greater than or equal to the provided value.                                             | number, string, date, timestamp |
    | eq                                      | The provided property is exactly equal to the provided value.                                                     | number, string, date, timestamp |
    | isNull                                  | The provided property is (or is not) null.                                                                        | all                             |
    | contains                                | The provided property contains the provided value.                                                                | array                           |
    | not                                     | The sub-query does not match.                                                                                     | N/A (applied on a query)        |
    | and                                     | All the sub-queries match.                                                                                        | N/A (applied on queries)        |
    | or                                      | At least one of the sub-queries match.                                                                            | N/A (applied on queries)        |
    | startsWith                              | The provided property starts with the provided term.                                                              | string                          |
    | containsAllTermsInOrderPrefixLastTerm   | The provided property contains all the terms provided in order. The last term can be a partial prefix match.      | string                          |
    | containsAllTermsInOrder                 | The provided property contains the provided terms as a substring.                                                 | string                          |
    | containsAnyTerm                         | The provided property contains at least one of the terms separated by whitespace.                                 | string                          |
    | containsAllTerms                        | The provided property contains all the terms separated by whitespace.                                             | string                          |

    Queries can be at most three levels deep. By default, terms are separated by whitespace or punctuation (`?!,:;-[](){}'"~`). Periods (`.`) on their own are ignored.
    Partial terms are not matched by terms filters except where explicitly noted.

    Attempting to use an unsupported query will result in a validation error. Third-party applications using this
    endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

    The `pageSize` parameter is a maximum. A page may contain fewer objects than requested if the
    objects in the page are large enough to reach an internal memory limit; this does not indicate
    that there are no more results. As long as the response contains a `nextPageToken`, the remaining
    objects can be retrieved by requesting subsequent pages.

    """
    result = client.ontologies.OntologyInterface.search(
        ontology=ontology,
        interface_type=interface_type,
        augmented_interface_property_types=json.loads(augmented_interface_property_types),
        augmented_properties=json.loads(augmented_properties),
        augmented_shared_property_types=json.loads(augmented_shared_property_types),
        other_interface_types=json.loads(other_interface_types),
        selected_interface_property_types=json.loads(selected_interface_property_types),
        selected_object_types=json.loads(selected_object_types),
        selected_shared_property_types=json.loads(selected_shared_property_types),
        branch=branch,
        order_by=None if order_by is None else json.loads(order_by),
        page_size=page_size,
        page_token=page_token,
        preview=preview,
        where=None if where is None else json.loads(where),
    )
    click.echo(repr(result))


@ontologies.group("ontology")
def ontologies_ontology():
    pass


@ontologies_ontology.command("get")
@click.argument("ontology", type=str, required=True)
@click.pass_obj
def ontologies_ontology_op_get(
    client: FoundryClient,
    ontology: str,
):
    """
    Gets a specific ontology for a given Ontology API name or RID.

    """
    result = client.ontologies.Ontology.get(
        ontology=ontology,
    )
    click.echo(repr(result))


@ontologies_ontology.command("get_full_metadata")
@click.argument("ontology", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to load metadata from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--include_action_type_full_metadata",
    type=bool,
    required=False,
    help="""When set to true, the `actionTypesFullMetadata` field of the response will be populated in addition to
`actionTypes`.
""",
)
@click.option(
    "--include_datasources",
    type=bool,
    required=False,
    help="""When set to `true`, the `datasources` field on each returned object type is populated with the
datasources backing it. Defaults to `false`.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_ontology_op_get_full_metadata(
    client: FoundryClient,
    ontology: str,
    branch: typing.Optional[str],
    include_action_type_full_metadata: typing.Optional[bool],
    include_datasources: typing.Optional[bool],
    preview: typing.Optional[bool],
):
    """
    Get the full Ontology metadata. This includes the objects, links, actions, queries, and interfaces.
    This endpoint is designed to return as much metadata as possible in a single request to support OSDK workflows.
    It may omit certain entities rather than fail the request.

    """
    result = client.ontologies.Ontology.get_full_metadata(
        ontology=ontology,
        branch=branch,
        include_action_type_full_metadata=include_action_type_full_metadata,
        include_datasources=include_datasources,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies_ontology.command("list")
@click.pass_obj
def ontologies_ontology_op_list(
    client: FoundryClient,
):
    """
    Lists the Ontologies visible to the current user.

    """
    result = client.ontologies.Ontology.list()
    click.echo(repr(result))


@ontologies_ontology.command("load_metadata")
@click.argument("ontology", type=str, required=True)
@click.option("--action_types", type=str, required=True, help="""""")
@click.option("--interface_types", type=str, required=True, help="""""")
@click.option("--link_types", type=str, required=True, help="""""")
@click.option("--object_types", type=str, required=True, help="""""")
@click.option("--query_types", type=str, required=True, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to load metadata from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--include_action_type_full_metadata",
    type=bool,
    required=False,
    help="""When set to `true`, the `actionTypesFullMetadata` field of the response will be populated in addition to
`actionTypes`.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_ontology_op_load_metadata(
    client: FoundryClient,
    ontology: str,
    action_types: str,
    interface_types: str,
    link_types: str,
    object_types: str,
    query_types: str,
    branch: typing.Optional[str],
    include_action_type_full_metadata: typing.Optional[bool],
    preview: typing.Optional[bool],
):
    """
    Load Ontology metadata for the requested object, link, action, query, and interface types.
    Requested object types include the backing datasources that the user has access to see.

    """
    result = client.ontologies.Ontology.load_metadata(
        ontology=ontology,
        action_types=json.loads(action_types),
        interface_types=json.loads(interface_types),
        link_types=json.loads(link_types),
        object_types=json.loads(object_types),
        query_types=json.loads(query_types),
        branch=branch,
        include_action_type_full_metadata=include_action_type_full_metadata,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies_ontology.group("query_type")
def ontologies_ontology_query_type():
    pass


@ontologies_ontology_query_type.command("get")
@click.argument("ontology", type=str, required=True)
@click.argument("query_api_name", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to load Query metadata from. Branches are an experimental feature and not all workflows
are supported.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.option(
    "--version",
    type=str,
    required=False,
    help="""The version of the Query to get. If not specified, the latest version is used. The latest version is
the one that was most recently published, including pre-release versions.
""",
)
@click.pass_obj
def ontologies_ontology_query_type_op_get(
    client: FoundryClient,
    ontology: str,
    query_api_name: str,
    branch: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
    version: typing.Optional[str],
):
    """
    Gets a specific query type with the given API name.

    """
    result = client.ontologies.Ontology.QueryType.get(
        ontology=ontology,
        query_api_name=query_api_name,
        branch=branch,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        version=version,
    )
    click.echo(repr(result))


@ontologies_ontology_query_type.command("get_by_rid_batch")
@click.argument("ontology", type=str, required=True)
@click.option("--requests", type=str, required=True, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to load the query type definitions from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_ontology_query_type_op_get_by_rid_batch(
    client: FoundryClient,
    ontology: str,
    requests: str,
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Gets a list of query types by RID in bulk.

    Query types are filtered from the response if they don't exist or the requesting token lacks the required
    permissions.

    The maximum batch size for this endpoint is 100.

    """
    result = client.ontologies.Ontology.QueryType.get_by_rid_batch(
        ontology=ontology,
        requests=json.loads(requests),
        branch=branch,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies_ontology_query_type.command("list")
@click.argument("ontology", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to list queries from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""The desired size of the page to be returned. Defaults to 100.
See [page sizes](https://palantir.com/docs/foundry/api/general/overview/paging/#page-sizes) for details.
""",
)
@click.option("--page_token", type=str, required=False, help="""""")
@click.pass_obj
def ontologies_ontology_query_type_op_list(
    client: FoundryClient,
    ontology: str,
    branch: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    Lists the query types for the given Ontology.

    Each query type is returned at its latest version. The latest version is the one that was most recently
    published, which may be a pre-release version.

    Each page may be smaller than the requested page size. However, it is guaranteed that if there are more
    results available, at least one result will be present in the response.

    """
    result = client.ontologies.Ontology.QueryType.list(
        ontology=ontology,
        branch=branch,
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@ontologies_ontology.group("object_type")
def ontologies_ontology_object_type():
    pass


@ontologies_ontology_object_type.command("get")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to load the object type definition from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--include_datasources",
    type=bool,
    required=False,
    help="""When set to `true`, the `datasources` field on the returned object type is populated with the
datasources backing it. Defaults to `false`.
""",
)
@click.pass_obj
def ontologies_ontology_object_type_op_get(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    branch: typing.Optional[str],
    include_datasources: typing.Optional[bool],
):
    """
    Gets a specific object type with the given API name.

    """
    result = client.ontologies.Ontology.ObjectType.get(
        ontology=ontology,
        object_type=object_type,
        branch=branch,
        include_datasources=include_datasources,
    )
    click.echo(repr(result))


@ontologies_ontology_object_type.command("get_by_rid_batch")
@click.argument("ontology", type=str, required=True)
@click.option("--requests", type=str, required=True, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to load the object type definitions from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_ontology_object_type_op_get_by_rid_batch(
    client: FoundryClient,
    ontology: str,
    requests: str,
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Gets a list of object types by RID in bulk.

    Object types are filtered from the response if they don't exist or the requesting token lacks the required
    permissions.

    The maximum batch size for this endpoint is 100.

    """
    result = client.ontologies.Ontology.ObjectType.get_by_rid_batch(
        ontology=ontology,
        requests=json.loads(requests),
        branch=branch,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies_ontology_object_type.command("get_edits_history")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch from which we will get edits history. If not specified, the default branch is used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option("--filters", type=str, required=False, help="""""")
@click.option("--include_all_previous_properties", type=bool, required=False, help="""""")
@click.option("--object_primary_key", type=str, required=False, help="""""")
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""The maximum number of edits to return per page. Defaults to 100.""",
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""Token for retrieving the next page of results""",
)
@click.option(
    "--scenario_rid",
    type=str,
    required=False,
    help="""The resource identifier of an ontology scenario to get edits history from.
""",
)
@click.option(
    "--sort_order", type=click.Choice(["newest_first", "oldest_first"]), required=False, help=""""""
)
@click.pass_obj
def ontologies_ontology_object_type_op_get_edits_history(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    branch: typing.Optional[str],
    filters: typing.Optional[str],
    include_all_previous_properties: typing.Optional[bool],
    object_primary_key: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    scenario_rid: typing.Optional[str],
    sort_order: typing.Optional[typing.Literal["newest_first", "oldest_first"]],
):
    """
    Returns the history of edits (additions, modifications, deletions) for objects of a
    specific object type. This endpoint provides visibility into all actions that have
    modified objects of this type.

    The edits are returned in reverse chronological order (most recent first) by default.

    Note that filters are ignored for OSv1 object types.

    """
    result = client.ontologies.Ontology.ObjectType.get_edits_history(
        ontology=ontology,
        object_type=object_type,
        branch=branch,
        filters=None if filters is None else json.loads(filters),
        include_all_previous_properties=include_all_previous_properties,
        object_primary_key=None if object_primary_key is None else json.loads(object_primary_key),
        page_size=page_size,
        page_token=page_token,
        scenario_rid=scenario_rid,
        sort_order=sort_order,
    )
    click.echo(repr(result))


@ontologies_ontology_object_type.command("get_full_metadata")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to load the action type definition from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--include_datasources",
    type=bool,
    required=False,
    help="""When set to `true`, the `datasources` field on the returned object type is populated with the
datasources backing it. Defaults to `false`.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.pass_obj
def ontologies_ontology_object_type_op_get_full_metadata(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    branch: typing.Optional[str],
    include_datasources: typing.Optional[bool],
    preview: typing.Optional[bool],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
):
    """
    Gets the full metadata for a specific object type with the given API name.

    """
    result = client.ontologies.Ontology.ObjectType.get_full_metadata(
        ontology=ontology,
        object_type=object_type,
        branch=branch,
        include_datasources=include_datasources,
        preview=preview,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    click.echo(repr(result))


@ontologies_ontology_object_type.command("get_full_metadata_batch")
@click.argument("ontology", type=str, required=True)
@click.option("--requests", type=str, required=True, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to load the object type definitions from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--include_datasources",
    type=bool,
    required=False,
    help="""When set to `true`, the `datasources` field on each returned object type is populated with the
datasources backing it. Defaults to `false`.
""",
)
@click.option(
    "--include_link_types",
    type=bool,
    required=False,
    help="""A flag that will return all outgoing link types for each requested object type in that object type's
`linkTypes`. When false or omitted, `linkTypes` is empty.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_ontology_object_type_op_get_full_metadata_batch(
    client: FoundryClient,
    ontology: str,
    requests: str,
    branch: typing.Optional[str],
    include_datasources: typing.Optional[bool],
    include_link_types: typing.Optional[bool],
    preview: typing.Optional[bool],
):
    """
    Gets the full metadata for a batch of object types, identified by their API names.

    Set `includeLinkTypes` to return every outgoing link type for each object type alongside its metadata,
    without needing to know the link type API names. Link types are ordered by their API name.

    Object types are returned in the order they were requested. Any that don't exist or that the requesting
    token lacks permissions for are silently omitted.

    The maximum batch size for this endpoint is 100.

    """
    result = client.ontologies.Ontology.ObjectType.get_full_metadata_batch(
        ontology=ontology,
        requests=json.loads(requests),
        branch=branch,
        include_datasources=include_datasources,
        include_link_types=include_link_types,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies_ontology_object_type.command("get_outgoing_link_type")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("link_type", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to get the outgoing link types for an object type from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.pass_obj
def ontologies_ontology_object_type_op_get_outgoing_link_type(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    link_type: str,
    branch: typing.Optional[str],
):
    """
    Get an outgoing link for an object type.

    """
    result = client.ontologies.Ontology.ObjectType.get_outgoing_link_type(
        ontology=ontology,
        object_type=object_type,
        link_type=link_type,
        branch=branch,
    )
    click.echo(repr(result))


@ontologies_ontology_object_type.command("get_outgoing_link_types_by_object_type_rid_batch")
@click.argument("ontology", type=str, required=True)
@click.option(
    "--filter_link_type_rids",
    type=str,
    required=True,
    help="""If the list is nonempty, only return outgoing link types with RIDs in the list.
If the list is omitted or empty, return all outgoing link types for each requested object type.
""",
)
@click.option("--requests", type=str, required=True, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to load the outgoing link type definitions from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_ontology_object_type_op_get_outgoing_link_types_by_object_type_rid_batch(
    client: FoundryClient,
    ontology: str,
    filter_link_type_rids: str,
    requests: str,
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Gets outgoing link types for a batch of object types, identified by their RIDs.

    For each requested object type, returns the list of outgoing link types visible to the
    requesting token. Optionally, results can be filtered to only include specific link type RIDs.

    Object types that don't exist or that the requesting token lacks permissions for are
    silently omitted from the response.

    The maximum batch size for this endpoint is 100.

    """
    result = client.ontologies.Ontology.ObjectType.get_outgoing_link_types_by_object_type_rid_batch(
        ontology=ontology,
        filter_link_type_rids=json.loads(filter_link_type_rids),
        requests=json.loads(requests),
        branch=branch,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies_ontology_object_type.command("list")
@click.argument("ontology", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to list the object types from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--include_datasources",
    type=bool,
    required=False,
    help="""When set to `true`, the `datasources` field on each returned object type is populated with the
datasources backing it. Defaults to `false`.
""",
)
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""The desired size of the page to be returned. Defaults to 500.
See [page sizes](https://palantir.com/docs/foundry/api/general/overview/paging/#page-sizes) for details.
""",
)
@click.option("--page_token", type=str, required=False, help="""""")
@click.pass_obj
def ontologies_ontology_object_type_op_list(
    client: FoundryClient,
    ontology: str,
    branch: typing.Optional[str],
    include_datasources: typing.Optional[bool],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    Lists the object types for the given Ontology.

    Each page may be smaller or larger than the requested page size. However, it is guaranteed that if there are
    more results available, at least one result will be present in the
    response.

    Note: the `aliases` field is not populated on this endpoint and will always be empty. To retrieve object type
    aliases, use the get-by-RID read paths (e.g. `getObjectTypeV2`).

    """
    result = client.ontologies.Ontology.ObjectType.list(
        ontology=ontology,
        branch=branch,
        include_datasources=include_datasources,
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@ontologies_ontology_object_type.command("list_outgoing_link_types")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to load the outgoing link types from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--page_size", type=int, required=False, help="""The desired size of the page to be returned."""
)
@click.option("--page_token", type=str, required=False, help="""""")
@click.pass_obj
def ontologies_ontology_object_type_op_list_outgoing_link_types(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    branch: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    List the outgoing links for an object type.

    """
    result = client.ontologies.Ontology.ObjectType.list_outgoing_link_types(
        ontology=ontology,
        object_type=object_type,
        branch=branch,
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@ontologies_ontology.group("action_type")
def ontologies_ontology_action_type():
    pass


@ontologies_ontology_action_type.command("get")
@click.argument("ontology", type=str, required=True)
@click.argument("action_type", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to load the action type definition from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.pass_obj
def ontologies_ontology_action_type_op_get(
    client: FoundryClient,
    ontology: str,
    action_type: str,
    branch: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
):
    """
    Gets a specific action type with the given API name.

    """
    result = client.ontologies.Ontology.ActionType.get(
        ontology=ontology,
        action_type=action_type,
        branch=branch,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    click.echo(repr(result))


@ontologies_ontology_action_type.command("get_by_rid")
@click.argument("ontology", type=str, required=True)
@click.argument("action_type_rid", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to load the action type definition from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.pass_obj
def ontologies_ontology_action_type_op_get_by_rid(
    client: FoundryClient,
    ontology: str,
    action_type_rid: str,
    branch: typing.Optional[str],
):
    """
    Gets a specific action type with the given RID.

    """
    result = client.ontologies.Ontology.ActionType.get_by_rid(
        ontology=ontology,
        action_type_rid=action_type_rid,
        branch=branch,
    )
    click.echo(repr(result))


@ontologies_ontology_action_type.command("get_by_rid_batch")
@click.argument("ontology", type=str, required=True)
@click.option("--requests", type=str, required=True, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to load the action type definitions from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_ontology_action_type_op_get_by_rid_batch(
    client: FoundryClient,
    ontology: str,
    requests: str,
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Gets a list of action types by RID in bulk.

    Action types are filtered from the response if they don't exist or the requesting token lacks the required
    permissions.

    The maximum batch size for this endpoint is 100.

    """
    result = client.ontologies.Ontology.ActionType.get_by_rid_batch(
        ontology=ontology,
        requests=json.loads(requests),
        branch=branch,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies_ontology_action_type.command("list")
@click.argument("ontology", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to list the action types from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""The desired size of the page to be returned. Defaults to 500.
See [page sizes](https://palantir.com/docs/foundry/api/general/overview/paging/#page-sizes) for details.
""",
)
@click.option("--page_token", type=str, required=False, help="""""")
@click.pass_obj
def ontologies_ontology_action_type_op_list(
    client: FoundryClient,
    ontology: str,
    branch: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    Lists the action types for the given Ontology.

    Each page may be smaller than the requested page size. However, it is guaranteed that if there are more
    results available, at least one result will be present in the response.

    """
    result = client.ontologies.Ontology.ActionType.list(
        ontology=ontology,
        branch=branch,
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@ontologies_ontology_action_type.command("search")
@click.argument("ontology", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to search the action types from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option("--fuzziness", type=str, required=False, help="""""")
@click.option("--order_by", type=str, required=False, help="""""")
@click.option("--page_size", type=int, required=False, help="""""")
@click.option("--page_token", type=str, required=False, help="""""")
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option("--where", type=str, required=False, help="""""")
@click.pass_obj
def ontologies_ontology_action_type_op_search(
    client: FoundryClient,
    ontology: str,
    branch: typing.Optional[str],
    fuzziness: typing.Optional[str],
    order_by: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
    where: typing.Optional[str],
):
    """
    Search for action types in the given Ontology that match the provided filters. Results are returned by
    relevance of the match unless an explicit `orderBy` is provided.

    Each page may be smaller than the requested page size. However, it is guaranteed that if there are more
    results available, at least one result will be present in the response. Search results are eventually
    consistent with the latest Ontology version and may lag slightly behind the last Ontology modification.

    """
    result = client.ontologies.Ontology.ActionType.search(
        ontology=ontology,
        branch=branch,
        fuzziness=None if fuzziness is None else json.loads(fuzziness),
        order_by=None if order_by is None else json.loads(order_by),
        page_size=page_size,
        page_token=page_token,
        preview=preview,
        where=None if where is None else json.loads(where),
    )
    click.echo(repr(result))


@ontologies.group("media_reference_property")
def ontologies_media_reference_property():
    pass


@ontologies_media_reference_property.command("get_media_content")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("primary_key", type=str, required=True)
@click.argument("property", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to read from. If not specified, the default branch will be used.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option(
    "--range",
    type=str,
    required=False,
    help="""The single byte range to read, for example `bytes=0-1023` or `bytes=1024-`.
""",
)
@click.option(
    "--scenario_rid",
    type=str,
    required=False,
    help="""The resource identifier of an ontology scenario to read the media reference property from.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.option(
    "--transaction_id",
    type=str,
    required=False,
    help="""The ID of an Ontology transaction to read from.
Transactions are an experimental feature and all workflows may not be supported.
""",
)
@click.pass_obj
def ontologies_media_reference_property_op_get_media_content(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    primary_key: str,
    property: str,
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
    range: typing.Optional[str],
    scenario_rid: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
    transaction_id: typing.Optional[str],
):
    """
    Gets the content of a media item referenced by this property.

    Supports a single byte range specified by the `Range` header as `bytes=start-end` or `bytes=start-`.
    A satisfiable range returns `206 Partial Content` with `Content-Range`, `Accept-Ranges`, and the
    content length of the returned range. An unsatisfiable range returns `416 Range Not Satisfiable`
    with `Content-Range: bytes */<total length>` and an empty body. Unsupported or malformed ranges
    are ignored, returning the full content with `200 OK`.

    """
    result = client.ontologies.MediaReferenceProperty.get_media_content(
        ontology=ontology,
        object_type=object_type,
        primary_key=primary_key,
        property=property,
        branch=branch,
        preview=preview,
        range=range,
        scenario_rid=scenario_rid,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        transaction_id=transaction_id,
    )
    click.echo(result)


@ontologies_media_reference_property.command("get_media_metadata")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("primary_key", type=str, required=True)
@click.argument("property", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to read from. If not specified, the default branch will be used.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option(
    "--scenario_rid",
    type=str,
    required=False,
    help="""The resource identifier of an ontology scenario to read the media reference property from.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.option(
    "--transaction_id",
    type=str,
    required=False,
    help="""The ID of an Ontology transaction to read from.
Transactions are an experimental feature and all workflows may not be supported.
""",
)
@click.pass_obj
def ontologies_media_reference_property_op_get_media_metadata(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    primary_key: str,
    property: str,
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
    scenario_rid: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
    transaction_id: typing.Optional[str],
):
    """
    Gets metadata about the media item referenced by this property.

    """
    result = client.ontologies.MediaReferenceProperty.get_media_metadata(
        ontology=ontology,
        object_type=object_type,
        primary_key=primary_key,
        property=property,
        branch=branch,
        preview=preview,
        scenario_rid=scenario_rid,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        transaction_id=transaction_id,
    )
    click.echo(repr(result))


@ontologies_media_reference_property.command("upload")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("property", type=str, required=True)
@click.argument("body", type=click.File("rb"), required=True)
@click.option(
    "--media_item_path",
    type=str,
    required=False,
    help="""A path for the media item within its backing media set. Required if the backing media set requires paths.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_media_reference_property_op_upload(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    property: str,
    body: io.BufferedReader,
    media_item_path: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    :::callout{theme=warning title=Warning}
    This endpoint is deprecated. Use the **Upload media** endpoint to upload a media item and receive a
    temporary media reference instead.
    :::
    Uploads a media item to the media set which backs the specified property.  The property must be backed by a single media set and branch, otherwise an error will be thrown.
    The body of the request must contain the binary content of the file and the `Content-Type` header must be `application/octet-stream`.

    """
    result = client.ontologies.MediaReferenceProperty.upload(
        ontology=ontology,
        object_type=object_type,
        property=property,
        body=body.read(),
        media_item_path=media_item_path,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies.group("linked_object")
def ontologies_linked_object():
    pass


@ontologies_linked_object.command("get_linked_object")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("primary_key", type=str, required=True)
@click.argument("link_type", type=str, required=True)
@click.argument("linked_object_primary_key", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to load the object set for multiple object types. If not specified, the default branch is used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--exclude_rid",
    type=bool,
    required=False,
    help="""A flag to exclude the retrieval of the `__rid` property. 
Setting this to true may improve performance of this endpoint for object types in OSV2.
""",
)
@click.option(
    "--load_ontology_defined_derived_properties",
    type=bool,
    required=False,
    help="""A flag to load ontology-defined derived properties (OTDPs) in the response. Defaults to false.
Only applies when no explicit property selection is provided; when specific properties are
selected, this flag has no effect and the selected properties are always returned.

This feature is experimental and not yet generally available.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.option(
    "--select",
    type=str,
    required=False,
    help="""The properties of the object type that should be included in the response. Omit this parameter to get all
the properties.
""",
)
@click.pass_obj
def ontologies_linked_object_op_get_linked_object(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    primary_key: str,
    link_type: str,
    linked_object_primary_key: str,
    branch: typing.Optional[str],
    exclude_rid: typing.Optional[bool],
    load_ontology_defined_derived_properties: typing.Optional[bool],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
    select: typing.Optional[str],
):
    """
    Get a specific linked object that originates from another object.

    If there is no link between the two objects, `LinkedObjectNotFound` is thrown.

    """
    result = client.ontologies.LinkedObject.get_linked_object(
        ontology=ontology,
        object_type=object_type,
        primary_key=primary_key,
        link_type=link_type,
        linked_object_primary_key=linked_object_primary_key,
        branch=branch,
        exclude_rid=exclude_rid,
        load_ontology_defined_derived_properties=load_ontology_defined_derived_properties,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        select=None if select is None else json.loads(select),
    )
    click.echo(repr(result))


@ontologies_linked_object.command("list_linked_objects")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("primary_key", type=str, required=True)
@click.argument("link_type", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to list linked objects from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--exclude_rid",
    type=bool,
    required=False,
    help="""A flag to exclude the retrieval of the `__rid` property. 
Setting this to true may improve performance of this endpoint for object types in OSV2.
""",
)
@click.option(
    "--load_ontology_defined_derived_properties",
    type=bool,
    required=False,
    help="""A flag to load ontology-defined derived properties (OTDPs) in the response. Defaults to false.
Only applies when no explicit property selection is provided; when specific properties are
selected, this flag has no effect and the selected properties are always returned.

This feature is experimental and not yet generally available.
""",
)
@click.option("--order_by", type=str, required=False, help="""""")
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""The desired size of the page to be returned. Defaults to 1,000.
See [page sizes](https://palantir.com/docs/foundry/api/general/overview/paging/#page-sizes) for details.
""",
)
@click.option("--page_token", type=str, required=False, help="""""")
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.option(
    "--select",
    type=str,
    required=False,
    help="""The properties of the object type that should be included in the response. Omit this parameter to get all
the properties.
""",
)
@click.option(
    "--snapshot",
    type=bool,
    required=False,
    help="""A flag to use snapshot consistency when paging.
Setting this to true will give you a consistent view from before you start paging through the results, ensuring you do not get duplicate or missing items.
Setting this to false will let new results enter as you page, but you may encounter duplicate or missing items.
This defaults to false if not specified, which means you will always get the latest results.
""",
)
@click.pass_obj
def ontologies_linked_object_op_list_linked_objects(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    primary_key: str,
    link_type: str,
    branch: typing.Optional[str],
    exclude_rid: typing.Optional[bool],
    load_ontology_defined_derived_properties: typing.Optional[bool],
    order_by: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
    select: typing.Optional[str],
    snapshot: typing.Optional[bool],
):
    """
    Lists the linked objects for a specific object and the given link type.

    Note that this endpoint does not guarantee consistency. Changes to the data could result in missing or
    repeated objects in the response pages.

    For Object Storage V1 backed objects, this endpoint returns a maximum of 10,000 objects. After 10,000 objects have been returned and if more objects
    are available, attempting to load another page will result in an `ObjectsExceededLimit` error being returned. There is no limit on Object Storage V2 backed objects.

    Each page may be smaller or larger than the requested page size. However, it
    is guaranteed that if there are more results available, at least one result will be present
    in the response.

    Note that null value properties will not be returned.

    """
    result = client.ontologies.LinkedObject.list_linked_objects(
        ontology=ontology,
        object_type=object_type,
        primary_key=primary_key,
        link_type=link_type,
        branch=branch,
        exclude_rid=exclude_rid,
        load_ontology_defined_derived_properties=load_ontology_defined_derived_properties,
        order_by=order_by,
        page_size=page_size,
        page_token=page_token,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        select=None if select is None else json.loads(select),
        snapshot=snapshot,
    )
    click.echo(repr(result))


@ontologies.group("geotemporal_series_property")
def ontologies_geotemporal_series_property():
    pass


@ontologies_geotemporal_series_property.command("load_geotemporal_series_entries")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("primary_key", type=str, required=True)
@click.argument("property", type=str, required=True)
@click.option(
    "--additional_properties",
    type=str,
    required=True,
    help="""The additional property API names to include in each entry. The "time" and "position" properties are always
included and do not need to be specified here. Use this to request additional geotemporal series metadata
properties such as "speed" or "heading". Properties that are not available for the underlying geotemporal
integration will be omitted from the response entries.
""",
)
@click.option("--range", type=str, required=True, help="""""")
@click.option("--page_size", type=int, required=False, help="""""")
@click.option("--page_token", type=str, required=False, help="""""")
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package RID of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.pass_obj
def ontologies_geotemporal_series_property_op_load_geotemporal_series_entries(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    primary_key: str,
    property: str,
    additional_properties: str,
    range: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
):
    """
    Load the geotemporal series entries for a given object's geotemporal series reference property within the
    specified time range.

    Each entry in the response is a map of property names to values, following the same structure as
    `OntologyObjectV2`. Use the `additionalProperties` field in the request to control which properties are included
    in each entry depending on the underlying geotemporal integration.

    Results are paginated. Use the `nextPageToken` from the response to retrieve subsequent pages.

    :::callout{theme=warning title=Warning}
      Geotemporal series integrations with only "cold storage" enabled are not supported.
    :::

    """
    result = client.ontologies.GeotemporalSeriesProperty.load_geotemporal_series_entries(
        ontology=ontology,
        object_type=object_type,
        primary_key=primary_key,
        property=property,
        additional_properties=json.loads(additional_properties),
        range=json.loads(range),
        page_size=page_size,
        page_token=page_token,
        preview=preview,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    click.echo(repr(result))


@ontologies.group("cipher_text_property")
def ontologies_cipher_text_property():
    pass


@ontologies_cipher_text_property.command("decrypt")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("primary_key", type=str, required=True)
@click.argument("property", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to read from. If not specified, the default branch will be used.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.pass_obj
def ontologies_cipher_text_property_op_decrypt(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    primary_key: str,
    property: str,
    branch: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
):
    """
    Decrypt the value of a ciphertext property.

    """
    result = client.ontologies.CipherTextProperty.decrypt(
        ontology=ontology,
        object_type=object_type,
        primary_key=primary_key,
        property=property,
        branch=branch,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    click.echo(repr(result))


@ontologies_cipher_text_property.command("encrypt")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("primary_key", type=str, required=True)
@click.argument("property", type=str, required=True)
@click.option("--plaintext", type=str, required=True, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to read from. If not specified, the default branch will be used.
""",
)
@click.option(
    "--cipher_channel_strategy",
    type=click.Choice(["PREFER_EXISTING", "PREFER_DEFAULT", "EXISTING_ONLY", "DEFAULT_ONLY"]),
    required=False,
    help="""The strategy controlling which Cipher Channel is used to encrypt the value. If not specified, defaults
to `PREFER_EXISTING`.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.pass_obj
def ontologies_cipher_text_property_op_encrypt(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    primary_key: str,
    property: str,
    plaintext: str,
    branch: typing.Optional[str],
    cipher_channel_strategy: typing.Optional[
        typing.Literal["PREFER_EXISTING", "PREFER_DEFAULT", "EXISTING_ONLY", "DEFAULT_ONLY"]
    ],
    preview: typing.Optional[bool],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
):
    """
    Encrypt a plaintext value into a CipherText value for the given object's CipherText property.

    The Cipher Channel used is resolved based on the supplied `cipherChannelStrategy`, using the channel of the
    object's existing ciphertext value and/or the default channel configured for the property in ontology metadata.

    """
    result = client.ontologies.CipherTextProperty.encrypt(
        ontology=ontology,
        object_type=object_type,
        primary_key=primary_key,
        property=property,
        plaintext=plaintext,
        branch=branch,
        cipher_channel_strategy=cipher_channel_strategy,
        preview=preview,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    click.echo(repr(result))


@ontologies_cipher_text_property.command("encrypt_with_default_channel")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("property", type=str, required=True)
@click.option("--plaintext", type=str, required=True, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to read from. If not specified, the default branch will be used.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.pass_obj
def ontologies_cipher_text_property_op_encrypt_with_default_channel(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    property: str,
    plaintext: str,
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
):
    """
    Encrypt a plaintext value into a CipherText value for the given object type property.

    The Cipher Channel used is the default channel configured for the property in ontology metadata. This
    endpoint requires the CipherText property to have a configured `defaultCipherChannelRid`; if none is
    configured an error will be thrown. To encrypt against the channel of an existing object's value, use the
    **Encrypt** endpoint that accepts a `primaryKey` instead.

    """
    result = client.ontologies.CipherTextProperty.encrypt_with_default_channel(
        ontology=ontology,
        object_type=object_type,
        property=property,
        plaintext=plaintext,
        branch=branch,
        preview=preview,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    click.echo(repr(result))


@ontologies.group("attachment_property")
def ontologies_attachment_property():
    pass


@ontologies_attachment_property.command("get_attachment")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("primary_key", type=str, required=True)
@click.argument("property", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to read from. If not specified, the default branch will be used.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.pass_obj
def ontologies_attachment_property_op_get_attachment(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    primary_key: str,
    property: str,
    branch: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
):
    """
    Get the metadata of attachments parented to the given object.

    """
    result = client.ontologies.AttachmentProperty.get_attachment(
        ontology=ontology,
        object_type=object_type,
        primary_key=primary_key,
        property=property,
        branch=branch,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    click.echo(repr(result))


@ontologies_attachment_property.command("get_attachment_by_rid")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("primary_key", type=str, required=True)
@click.argument("property", type=str, required=True)
@click.argument("attachment_rid", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to read from. If not specified, the default branch will be used.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.pass_obj
def ontologies_attachment_property_op_get_attachment_by_rid(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    primary_key: str,
    property: str,
    attachment_rid: str,
    branch: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
):
    """
    Get the metadata of a particular attachment in an attachment list.

    """
    result = client.ontologies.AttachmentProperty.get_attachment_by_rid(
        ontology=ontology,
        object_type=object_type,
        primary_key=primary_key,
        property=property,
        attachment_rid=attachment_rid,
        branch=branch,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    click.echo(repr(result))


@ontologies_attachment_property.command("read_attachment")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("primary_key", type=str, required=True)
@click.argument("property", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to read from. If not specified, the default branch will be used.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.pass_obj
def ontologies_attachment_property_op_read_attachment(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    primary_key: str,
    property: str,
    branch: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
):
    """
    Get the content of an attachment.

    """
    result = client.ontologies.AttachmentProperty.read_attachment(
        ontology=ontology,
        object_type=object_type,
        primary_key=primary_key,
        property=property,
        branch=branch,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    click.echo(result)


@ontologies_attachment_property.command("read_attachment_by_rid")
@click.argument("ontology", type=str, required=True)
@click.argument("object_type", type=str, required=True)
@click.argument("primary_key", type=str, required=True)
@click.argument("property", type=str, required=True)
@click.argument("attachment_rid", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to read from. If not specified, the default branch will be used.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.pass_obj
def ontologies_attachment_property_op_read_attachment_by_rid(
    client: FoundryClient,
    ontology: str,
    object_type: str,
    primary_key: str,
    property: str,
    attachment_rid: str,
    branch: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
):
    """
    Get the content of an attachment by its RID.

    The RID must exist in the attachment array of the property.

    """
    result = client.ontologies.AttachmentProperty.read_attachment_by_rid(
        ontology=ontology,
        object_type=object_type,
        primary_key=primary_key,
        property=property,
        attachment_rid=attachment_rid,
        branch=branch,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    click.echo(result)


@ontologies.group("attachment")
def ontologies_attachment():
    pass


@ontologies_attachment.command("get")
@click.argument("attachment_rid", type=str, required=True)
@click.pass_obj
def ontologies_attachment_op_get(
    client: FoundryClient,
    attachment_rid: str,
):
    """
    Get the metadata of an attachment.

    """
    result = client.ontologies.Attachment.get(
        attachment_rid=attachment_rid,
    )
    click.echo(repr(result))


@ontologies_attachment.command("read")
@click.argument("attachment_rid", type=str, required=True)
@click.pass_obj
def ontologies_attachment_op_read(
    client: FoundryClient,
    attachment_rid: str,
):
    """
    Get the content of an attachment.

    """
    result = client.ontologies.Attachment.read(
        attachment_rid=attachment_rid,
    )
    click.echo(result)


@ontologies_attachment.command("upload")
@click.argument("body", type=click.File("rb"), required=True)
@click.option(
    "--content_length",
    type=int,
    required=True,
    help="""The size in bytes of the file content being uploaded.""",
)
@click.option(
    "--content_type", type=str, required=True, help="""The media type of the file being uploaded."""
)
@click.option(
    "--filename", type=str, required=True, help="""The name of the file being uploaded."""
)
@click.pass_obj
def ontologies_attachment_op_upload(
    client: FoundryClient,
    body: io.BufferedReader,
    content_length: int,
    content_type: str,
    filename: str,
):
    """
    Upload an attachment to use in an action. Any attachment which has not been linked to an object via
    an action within one hour after upload will be removed.
    Previously mapped attachments which are not connected to any object anymore are also removed on
    a biweekly basis.
    The body of the request must contain the binary content of the file and the `Content-Type` header must be `application/octet-stream`.

    """
    result = client.ontologies.Attachment.upload(
        body=body.read(),
        content_length=content_length,
        content_type=content_type,
        filename=filename,
    )
    click.echo(repr(result))


@ontologies_attachment.command("upload_with_rid")
@click.argument("attachment_rid", type=str, required=True)
@click.argument("body", type=click.File("rb"), required=True)
@click.option(
    "--content_length",
    type=int,
    required=True,
    help="""The size in bytes of the file content being uploaded.""",
)
@click.option(
    "--content_type", type=str, required=True, help="""The media type of the file being uploaded."""
)
@click.option(
    "--filename", type=str, required=True, help="""The name of the file being uploaded."""
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_attachment_op_upload_with_rid(
    client: FoundryClient,
    attachment_rid: str,
    body: io.BufferedReader,
    content_length: int,
    content_type: str,
    filename: str,
    preview: typing.Optional[bool],
):
    """
    This endpoint is identical to `/v2/ontologies/attachments/upload` but additionally accepts a previously
    generated `AttachmentRid`.

    """
    result = client.ontologies.Attachment.upload_with_rid(
        attachment_rid=attachment_rid,
        body=body.read(),
        content_length=content_length,
        content_type=content_type,
        filename=filename,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies.group("action_type_full_metadata")
def ontologies_action_type_full_metadata():
    pass


@ontologies_action_type_full_metadata.command("get")
@click.argument("ontology", type=str, required=True)
@click.argument("action_type", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to load the action type definition from. If not specified, the default branch will be used.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_action_type_full_metadata_op_get(
    client: FoundryClient,
    ontology: str,
    action_type: str,
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Gets the full metadata associated with an action type.

    """
    result = client.ontologies.ActionTypeFullMetadata.get(
        ontology=ontology,
        action_type=action_type,
        branch=branch,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies_action_type_full_metadata.command("get_full_metadata_batch")
@click.argument("ontology", type=str, required=True)
@click.option("--requests", type=str, required=True, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to load the action type definitions from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_action_type_full_metadata_op_get_full_metadata_batch(
    client: FoundryClient,
    ontology: str,
    requests: str,
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Gets a list of action types with full metadata (parameters and logic rules) by their API names in
    bulk.

    Action types are filtered from the response if they don't exist, the requesting token lacks the
    required permissions, or any of their logic rules are not supported by this API, so the response may
    contain fewer entries than requested.

    The maximum batch size for this endpoint is 100.

    """
    result = client.ontologies.ActionTypeFullMetadata.get_full_metadata_batch(
        ontology=ontology,
        requests=json.loads(requests),
        branch=branch,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies_action_type_full_metadata.command("list")
@click.argument("ontology", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to list the action types from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--object_type_api_names",
    type=str,
    required=False,
    help="""A set of object type API names that can be used to filter which actions are returned.
""",
)
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""The desired size of the page to be returned. Defaults to 500.
See [page sizes](https://palantir.com/docs/foundry/api/general/overview/paging/#page-sizes) for details.
""",
)
@click.option("--page_token", type=str, required=False, help="""""")
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.pass_obj
def ontologies_action_type_full_metadata_op_list(
    client: FoundryClient,
    ontology: str,
    branch: typing.Optional[str],
    object_type_api_names: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Lists the action types (with full metadata) for the given Ontology.

    Each page may be smaller than the requested page size. However, it is guaranteed that if there are more
    results available, at least one result will be present in the response.

    """
    result = client.ontologies.ActionTypeFullMetadata.list(
        ontology=ontology,
        branch=branch,
        object_type_api_names=(
            None if object_type_api_names is None else json.loads(object_type_api_names)
        ),
        page_size=page_size,
        page_token=page_token,
        preview=preview,
    )
    click.echo(repr(result))


@ontologies_action_type_full_metadata.command("search")
@click.argument("ontology", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to search the action types from. If not specified, the default branch will be used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option("--fuzziness", type=str, required=False, help="""""")
@click.option("--order_by", type=str, required=False, help="""""")
@click.option("--page_size", type=int, required=False, help="""""")
@click.option("--page_token", type=str, required=False, help="""""")
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option("--where", type=str, required=False, help="""""")
@click.pass_obj
def ontologies_action_type_full_metadata_op_search(
    client: FoundryClient,
    ontology: str,
    branch: typing.Optional[str],
    fuzziness: typing.Optional[str],
    order_by: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
    where: typing.Optional[str],
):
    """
    Search for action types in the given Ontology that match the provided filters. Full action type metadata
    results are returned by relevance of the match unless an explicit `orderBy` is provided.

    Action types with logic rules that cannot be represented in the API are omitted from the results.
    As a consequence, totalCount counts all matching action types in the Ontology and may exceed the number
    of results returned across all pages, and an individual page may be empty even when nextPageToken is present.

    """
    result = client.ontologies.ActionTypeFullMetadata.search(
        ontology=ontology,
        branch=branch,
        fuzziness=None if fuzziness is None else json.loads(fuzziness),
        order_by=None if order_by is None else json.loads(order_by),
        page_size=page_size,
        page_token=page_token,
        preview=preview,
        where=None if where is None else json.loads(where),
    )
    click.echo(repr(result))


@ontologies.group("action")
def ontologies_action():
    pass


@ontologies_action.command("apply")
@click.argument("ontology", type=str, required=True)
@click.argument("action", type=str, required=True)
@click.option("--parameters", type=str, required=True, help="""""")
@click.option(
    "--attribution",
    type=str,
    required=False,
    help="""The Attribution to be used when executing this request.
""",
)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to apply the action against. If not specified, the default branch is used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option("--options", type=str, required=False, help="""""")
@click.option(
    "--scenario_rid",
    type=str,
    required=False,
    help="""The resource identifier of an ontology scenario to apply the action against.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.option(
    "--trace_parent",
    type=str,
    required=False,
    help="""The W3C trace parent header included in the request.
""",
)
@click.option(
    "--trace_state",
    type=str,
    required=False,
    help="""The W3C trace state header included in the request.
""",
)
@click.option(
    "--transaction_id",
    type=str,
    required=False,
    help="""The ID of an Ontology transaction to apply the action against.
Transactions are an experimental feature and all workflows may not be supported.
""",
)
@click.pass_obj
def ontologies_action_op_apply(
    client: FoundryClient,
    ontology: str,
    action: str,
    parameters: str,
    attribution: typing.Optional[str],
    branch: typing.Optional[str],
    options: typing.Optional[str],
    scenario_rid: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
    trace_parent: typing.Optional[str],
    trace_state: typing.Optional[str],
    transaction_id: typing.Optional[str],
):
    """
    Applies an action using the given parameters.

    Changes to objects or links stored in Object Storage V1 are eventually consistent and may take some time to be visible.
    Edits to objects or links in Object Storage V2 will be visible immediately after the action completes.

    Note that a 200 HTTP status code only indicates that the request was received and processed by the server.
    See the validation result in the response body to determine if the action was applied successfully.

    Omitted parameters use their configured [default values](https://palantir.com/docs/foundry/action-types/parameters-default-value/).
    Without a configured default, omitted scalar parameters resolve to null and list parameters resolve to empty lists.
    Passing null explicitly does not use the parameter's default value. The resolved values must pass action validation.

    For rules-based actions, a property edit configured to use a parameter writes the resolved parameter value.
    Omitting that parameter does not by itself preserve the property's existing value.

    """
    result = client.ontologies.Action.apply(
        ontology=ontology,
        action=action,
        parameters=json.loads(parameters),
        attribution=attribution,
        branch=branch,
        options=None if options is None else json.loads(options),
        scenario_rid=scenario_rid,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        trace_parent=trace_parent,
        trace_state=trace_state,
        transaction_id=transaction_id,
    )
    click.echo(repr(result))


@ontologies_action.command("apply_batch")
@click.argument("ontology", type=str, required=True)
@click.argument("action", type=str, required=True)
@click.option("--requests", type=str, required=True, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to apply the action against. If not specified, the default branch is used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option("--options", type=str, required=False, help="""""")
@click.option(
    "--scenario_rid",
    type=str,
    required=False,
    help="""The resource identifier of an ontology scenario to apply the actions against.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.pass_obj
def ontologies_action_op_apply_batch(
    client: FoundryClient,
    ontology: str,
    action: str,
    requests: str,
    branch: typing.Optional[str],
    options: typing.Optional[str],
    scenario_rid: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
):
    """
    Applies multiple actions (of the same Action Type) using the given parameters.

    Changes to objects or links stored in Object Storage V1 are eventually consistent and may take some time to be visible.
    Edits to objects or links in Object Storage V2 will be visible immediately after the action completes.

    Up to 20 actions may be applied in one call. Actions that only modify objects in Object Storage v2 and do not
    call Functions may receive a higher limit.

    Omitted parameters use their configured [default values](https://palantir.com/docs/foundry/action-types/parameters-default-value/).
    Without a configured default, omitted scalar parameters resolve to null and list parameters resolve to empty lists.
    Passing null explicitly does not use the parameter's default value. The resolved values must pass action validation.

    For rules-based actions, a property edit configured to use a parameter writes the resolved parameter value.
    Omitting that parameter does not by itself preserve the property's existing value.

    Note that [notifications](https://palantir.com/docs/foundry/action-types/notifications/) are not currently supported by this endpoint.

    """
    result = client.ontologies.Action.apply_batch(
        ontology=ontology,
        action=action,
        requests=json.loads(requests),
        branch=branch,
        options=None if options is None else json.loads(options),
        scenario_rid=scenario_rid,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    click.echo(repr(result))


@ontologies_action.command("apply_batch_with_overrides")
@click.argument("ontology", type=str, required=True)
@click.argument("action", type=str, required=True)
@click.option("--requests", type=str, required=True, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to apply the action against. If not specified, the default branch is used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option("--options", type=str, required=False, help="""""")
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option(
    "--scenario_rid",
    type=str,
    required=False,
    help="""The resource identifier of an ontology scenario to apply the actions against.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.pass_obj
def ontologies_action_op_apply_batch_with_overrides(
    client: FoundryClient,
    ontology: str,
    action: str,
    requests: str,
    branch: typing.Optional[str],
    options: typing.Optional[str],
    preview: typing.Optional[bool],
    scenario_rid: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
):
    """
    Applies multiple actions (of the same Action Type) with per-item overrides
    for UniqueIdentifier and CurrentTime generated action parameters.

    Changes to objects or links stored in Object Storage V1 are eventually consistent and may take some time to be visible.
    Edits to objects or links in Object Storage V2 will be visible immediately after the action completes.

    Up to 20 actions may be applied in one call. Actions that only modify objects in Object Storage v2 and do not
    call Functions may receive a higher limit.

    Note that [notifications](https://palantir.com/docs/foundry/action-types/notifications/) are not currently supported by this endpoint.

    """
    result = client.ontologies.Action.apply_batch_with_overrides(
        ontology=ontology,
        action=action,
        requests=json.loads(requests),
        branch=branch,
        options=None if options is None else json.loads(options),
        preview=preview,
        scenario_rid=scenario_rid,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    click.echo(repr(result))


@ontologies_action.command("apply_with_overrides")
@click.argument("ontology", type=str, required=True)
@click.argument("action", type=str, required=True)
@click.option("--overrides", type=str, required=True, help="""""")
@click.option("--request", type=str, required=True, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to apply the action against. If not specified, the default branch is used.
Branches are an experimental feature and not all workflows are supported.
""",
)
@click.option(
    "--idempotency_key",
    type=str,
    required=False,
    help="""A client-generated random UUID that lets this request be retried without applying the action's Ontology
edits more than once. Generate a new key for each logical request, and reuse it only to retry that request.

While an earlier request with the same key is being processed, retries fail with `ApplyActionAlreadyStarted`.
Once it has succeeded, retries fail with `ApplyActionAlreadyCompleted` and the action is not applied again;
the original edits and return value are not returned. If it failed, or its validation result was INVALID, retries 
also fail, though not necessarily with the same error or response. Use a new key to apply the action again. A 
key reused with different parameters or overrides is treated as a retry of the earlier request.

A request that is still processing after 10 minutes no longer blocks retries, which may then apply the
action again. Keys are retained for one week. The key is ignored when `request.options.mode` is
`VALIDATE_ONLY`.

Only Ontology edits are deduplicated. Side effects configured on the action type, such as notifications and
webhooks, and the effects of functions called by the action are not guaranteed to happen only once.
""",
)
@click.option(
    "--preview",
    type=bool,
    required=False,
    help="""A boolean flag that, when set to true, enables the use of beta features in preview mode.
""",
)
@click.option(
    "--scenario_rid",
    type=str,
    required=False,
    help="""The resource identifier of an ontology scenario to apply the action against.
""",
)
@click.option(
    "--sdk_package_rid",
    type=str,
    required=False,
    help="""The package rid of the generated SDK.
""",
)
@click.option(
    "--sdk_version",
    type=str,
    required=False,
    help="""The version of the generated SDK.
""",
)
@click.option(
    "--transaction_id",
    type=str,
    required=False,
    help="""The ID of an Ontology transaction to apply the action against.
Transactions are an experimental feature and all workflows may not be supported.
""",
)
@click.pass_obj
def ontologies_action_op_apply_with_overrides(
    client: FoundryClient,
    ontology: str,
    action: str,
    overrides: str,
    request: str,
    branch: typing.Optional[str],
    idempotency_key: typing.Optional[str],
    preview: typing.Optional[bool],
    scenario_rid: typing.Optional[str],
    sdk_package_rid: typing.Optional[str],
    sdk_version: typing.Optional[str],
    transaction_id: typing.Optional[str],
):
    """
    Same as regular apply action operation, but allows specifying overrides for UniqueIdentifier and
    CurrentTime generated action parameters.

    """
    result = client.ontologies.Action.apply_with_overrides(
        ontology=ontology,
        action=action,
        overrides=json.loads(overrides),
        request=json.loads(request),
        branch=branch,
        idempotency_key=idempotency_key,
        preview=preview,
        scenario_rid=scenario_rid,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        transaction_id=transaction_id,
    )
    click.echo(repr(result))


@cli.group("orchestration")
def orchestration():
    pass


@orchestration.group("schedule_version")
def orchestration_schedule_version():
    pass


@orchestration_schedule_version.command("get")
@click.argument("schedule_version_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def orchestration_schedule_version_op_get(
    client: FoundryClient,
    schedule_version_rid: str,
    preview: typing.Optional[bool],
):
    """
    Get the ScheduleVersion with the specified rid.
    """
    result = client.orchestration.ScheduleVersion.get(
        schedule_version_rid=schedule_version_rid,
        preview=preview,
    )
    click.echo(repr(result))


@orchestration_schedule_version.command("schedule")
@click.argument("schedule_version_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def orchestration_schedule_version_op_schedule(
    client: FoundryClient,
    schedule_version_rid: str,
    preview: typing.Optional[bool],
):
    """ """
    result = client.orchestration.ScheduleVersion.schedule(
        schedule_version_rid=schedule_version_rid,
        preview=preview,
    )
    click.echo(repr(result))


@orchestration.group("schedule_run")
def orchestration_schedule_run():
    pass


@orchestration.group("schedule")
def orchestration_schedule():
    pass


@orchestration_schedule.command("create")
@click.option("--action", type=str, required=True, help="""""")
@click.option("--description", type=str, required=False, help="""""")
@click.option("--display_name", type=str, required=False, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option("--scope_mode", type=str, required=False, help="""""")
@click.option(
    "--trigger",
    type=str,
    required=False,
    help="""The schedule trigger. If the requesting user does not have
permission to see the trigger, this will be empty.
""",
)
@click.pass_obj
def orchestration_schedule_op_create(
    client: FoundryClient,
    action: str,
    description: typing.Optional[str],
    display_name: typing.Optional[str],
    preview: typing.Optional[bool],
    scope_mode: typing.Optional[str],
    trigger: typing.Optional[str],
):
    """
    Creates a new Schedule.

    :::callout{theme=warning title=Warning}
    If the schedule is created in user-scoped mode, outputs to build will be discovered based on resources
    that the user has access to. If the user's permissions change later, this could change the outputs that
    will be built or cause builds to fail. Consider using a project-scoped schedule instead.
    :::

    """
    result = client.orchestration.Schedule.create(
        action=json.loads(action),
        description=description,
        display_name=display_name,
        preview=preview,
        scope_mode=None if scope_mode is None else json.loads(scope_mode),
        trigger=None if trigger is None else json.loads(trigger),
    )
    click.echo(repr(result))


@orchestration_schedule.command("delete")
@click.argument("schedule_rid", type=str, required=True)
@click.pass_obj
def orchestration_schedule_op_delete(
    client: FoundryClient,
    schedule_rid: str,
):
    """
    Delete the Schedule with the specified rid.
    """
    result = client.orchestration.Schedule.delete(
        schedule_rid=schedule_rid,
    )
    click.echo(repr(result))


@orchestration_schedule.command("get")
@click.argument("schedule_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def orchestration_schedule_op_get(
    client: FoundryClient,
    schedule_rid: str,
    preview: typing.Optional[bool],
):
    """
    Get the Schedule with the specified rid.
    """
    result = client.orchestration.Schedule.get(
        schedule_rid=schedule_rid,
        preview=preview,
    )
    click.echo(repr(result))


@orchestration_schedule.command("get_affected_resources")
@click.argument("schedule_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def orchestration_schedule_op_get_affected_resources(
    client: FoundryClient,
    schedule_rid: str,
    preview: typing.Optional[bool],
):
    """ """
    result = client.orchestration.Schedule.get_affected_resources(
        schedule_rid=schedule_rid,
        preview=preview,
    )
    click.echo(repr(result))


@orchestration_schedule.command("get_batch")
@click.argument("body", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def orchestration_schedule_op_get_batch(
    client: FoundryClient,
    body: str,
    preview: typing.Optional[bool],
):
    """
    Fetch multiple schedules in a single request. Schedules not found or inaccessible to the user will be
    omitted from the response.


    The maximum batch size for this endpoint is 1000.
    """
    result = client.orchestration.Schedule.get_batch(
        body=json.loads(body),
        preview=preview,
    )
    click.echo(repr(result))


@orchestration_schedule.command("pause")
@click.argument("schedule_rid", type=str, required=True)
@click.pass_obj
def orchestration_schedule_op_pause(
    client: FoundryClient,
    schedule_rid: str,
):
    """ """
    result = client.orchestration.Schedule.pause(
        schedule_rid=schedule_rid,
    )
    click.echo(repr(result))


@orchestration_schedule.command("replace")
@click.argument("schedule_rid", type=str, required=True)
@click.option("--action", type=str, required=True, help="""""")
@click.option("--description", type=str, required=False, help="""""")
@click.option("--display_name", type=str, required=False, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option("--scope_mode", type=str, required=False, help="""""")
@click.option(
    "--trigger",
    type=str,
    required=False,
    help="""The schedule trigger. If the requesting user does not have
permission to see the trigger, this will be empty.
""",
)
@click.pass_obj
def orchestration_schedule_op_replace(
    client: FoundryClient,
    schedule_rid: str,
    action: str,
    description: typing.Optional[str],
    display_name: typing.Optional[str],
    preview: typing.Optional[bool],
    scope_mode: typing.Optional[str],
    trigger: typing.Optional[str],
):
    """
    Replaces the Schedule with the specified rid.

    :::callout{theme=warning title=Warning}
    If the schedule is configured in user-scoped mode, outputs to build will be discovered based on resources
    that the user has access to. If the user's permissions change later, this could change the outputs that
    will be built or cause builds to fail. Consider using a project-scoped schedule instead.
    :::

    """
    result = client.orchestration.Schedule.replace(
        schedule_rid=schedule_rid,
        action=json.loads(action),
        description=description,
        display_name=display_name,
        preview=preview,
        scope_mode=None if scope_mode is None else json.loads(scope_mode),
        trigger=None if trigger is None else json.loads(trigger),
    )
    click.echo(repr(result))


@orchestration_schedule.command("run")
@click.argument("schedule_rid", type=str, required=True)
@click.pass_obj
def orchestration_schedule_op_run(
    client: FoundryClient,
    schedule_rid: str,
):
    """ """
    result = client.orchestration.Schedule.run(
        schedule_rid=schedule_rid,
    )
    click.echo(repr(result))


@orchestration_schedule.command("runs")
@click.argument("schedule_rid", type=str, required=True)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.pass_obj
def orchestration_schedule_op_runs(
    client: FoundryClient,
    schedule_rid: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    Get the most recent runs of a Schedule. If no page size is provided, a page size of 100 will be used.

    """
    result = client.orchestration.Schedule.runs(
        schedule_rid=schedule_rid,
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@orchestration_schedule.command("unpause")
@click.argument("schedule_rid", type=str, required=True)
@click.pass_obj
def orchestration_schedule_op_unpause(
    client: FoundryClient,
    schedule_rid: str,
):
    """ """
    result = client.orchestration.Schedule.unpause(
        schedule_rid=schedule_rid,
    )
    click.echo(repr(result))


@orchestration.group("job")
def orchestration_job():
    pass


@orchestration_job.command("get")
@click.argument("job_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def orchestration_job_op_get(
    client: FoundryClient,
    job_rid: str,
    preview: typing.Optional[bool],
):
    """
    Get the Job with the specified rid.

    Users are allowed to make a maximum of **4 requests per second** and **25 concurrent requests**.

    """
    result = client.orchestration.Job.get(
        job_rid=job_rid,
        preview=preview,
    )
    click.echo(repr(result))


@orchestration_job.command("get_batch")
@click.argument("body", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def orchestration_job_op_get_batch(
    client: FoundryClient,
    body: str,
    preview: typing.Optional[bool],
):
    """
    Execute multiple get requests on Job.

    Users are allowed to make a maximum of **4 requests per second** and **25 concurrent requests**.


    The maximum batch size for this endpoint is 500.
    """
    result = client.orchestration.Job.get_batch(
        body=json.loads(body),
        preview=preview,
    )
    click.echo(repr(result))


@orchestration.group("build")
def orchestration_build():
    pass


@orchestration_build.command("cancel")
@click.argument("build_rid", type=str, required=True)
@click.pass_obj
def orchestration_build_op_cancel(
    client: FoundryClient,
    build_rid: str,
):
    """
    Request a cancellation for all unfinished jobs in a build. The build's status will not update immediately. This endpoint is asynchronous and a success response indicates that the cancellation request has been acknowledged and the build is expected to be canceled soon. If the build has already finished or finishes shortly after the request and before the cancellation, the build will not change.

    """
    result = client.orchestration.Build.cancel(
        build_rid=build_rid,
    )
    click.echo(repr(result))


@orchestration_build.command("create")
@click.option("--fallback_branches", type=str, required=True, help="""""")
@click.option("--target", type=str, required=True, help="""The targets of the schedule.""")
@click.option("--abort_on_failure", type=bool, required=False, help="""""")
@click.option(
    "--branch_name", type=str, required=False, help="""The target branch the build should run on."""
)
@click.option("--force_build", type=bool, required=False, help="""""")
@click.option("--notifications_enabled", type=bool, required=False, help="""""")
@click.option("--retry_backoff_duration", type=str, required=False, help="""""")
@click.option(
    "--retry_count",
    type=int,
    required=False,
    help="""The number of retry attempts for failed jobs.""",
)
@click.pass_obj
def orchestration_build_op_create(
    client: FoundryClient,
    fallback_branches: str,
    target: str,
    abort_on_failure: typing.Optional[bool],
    branch_name: typing.Optional[str],
    force_build: typing.Optional[bool],
    notifications_enabled: typing.Optional[bool],
    retry_backoff_duration: typing.Optional[str],
    retry_count: typing.Optional[int],
):
    """ """
    result = client.orchestration.Build.create(
        fallback_branches=json.loads(fallback_branches),
        target=json.loads(target),
        abort_on_failure=abort_on_failure,
        branch_name=branch_name,
        force_build=force_build,
        notifications_enabled=notifications_enabled,
        retry_backoff_duration=(
            None if retry_backoff_duration is None else json.loads(retry_backoff_duration)
        ),
        retry_count=retry_count,
    )
    click.echo(repr(result))


@orchestration_build.command("get")
@click.argument("build_rid", type=str, required=True)
@click.pass_obj
def orchestration_build_op_get(
    client: FoundryClient,
    build_rid: str,
):
    """
    Get the Build with the specified rid.

    Users are allowed to make a maximum of **4 requests per second** and **25 concurrent requests**.

    """
    result = client.orchestration.Build.get(
        build_rid=build_rid,
    )
    click.echo(repr(result))


@orchestration_build.command("get_batch")
@click.argument("body", type=str, required=True)
@click.pass_obj
def orchestration_build_op_get_batch(
    client: FoundryClient,
    body: str,
):
    """
    Execute multiple get requests on Build.

    Users are allowed to make a maximum of **4 requests per second** and **25 concurrent requests**.


    The maximum batch size for this endpoint is 100.
    """
    result = client.orchestration.Build.get_batch(
        body=json.loads(body),
    )
    click.echo(repr(result))


@orchestration_build.command("jobs")
@click.argument("build_rid", type=str, required=True)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.pass_obj
def orchestration_build_op_jobs(
    client: FoundryClient,
    build_rid: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    Get the Jobs in the Build.
    """
    result = client.orchestration.Build.jobs(
        build_rid=build_rid,
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@orchestration_build.command("search")
@click.option("--where", type=str, required=True, help="""""")
@click.option("--order_by", type=str, required=False, help="""""")
@click.option(
    "--page_size",
    type=int,
    required=False,
    help="""The page size for the search request. If no value is provided, a default of `100` will be used.
""",
)
@click.option("--page_token", type=str, required=False, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def orchestration_build_op_search(
    client: FoundryClient,
    where: str,
    order_by: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Search for Builds.
    """
    result = client.orchestration.Build.search(
        where=json.loads(where),
        order_by=None if order_by is None else json.loads(order_by),
        page_size=page_size,
        page_token=page_token,
        preview=preview,
    )
    click.echo(repr(result))


@cli.group("sql_queries")
def sql_queries():
    pass


@sql_queries.group("sql_query")
def sql_queries_sql_query():
    pass


@sql_queries_sql_query.command("cancel")
@click.argument("sql_query_id", type=str, required=True)
@click.pass_obj
def sql_queries_sql_query_op_cancel(
    client: FoundryClient,
    sql_query_id: str,
):
    """
    Cancels a query. If the query is no longer running this is effectively a no-op.

    """
    result = client.sql_queries.SqlQuery.cancel(
        sql_query_id=sql_query_id,
    )
    click.echo(repr(result))


@sql_queries_sql_query.command("execute")
@click.option(
    "--query",
    type=str,
    required=True,
    help="""The SQL query to execute. Queries should conform to the
[Spark SQL dialect](https://spark.apache.org/docs/latest/sql-ref.html). This supports SELECT
queries only. Datasets can be referenced in SQL queries by path or by RID. See the 
[documentation](https://www.palantir.com/docs/foundry/analytics-connectivity/odbc-jdbc-drivers/#use-sql-to-query-foundry-datasets)
for more details.
""",
)
@click.option(
    "--fallback_branch_ids",
    type=str,
    required=False,
    help="""The list of branch ids to use as fallbacks if the query fails to execute on the primary branch. If a
is not explicitly provided in the SQL query, the resource will be queried on the first fallback branch
provided that exists. If no fallback branches are provided the default branch is used. This is
`master` for most enrollments.
""",
)
@click.option(
    "--serialization_format",
    type=click.Choice(["ARROW", "CSV"]),
    required=False,
    help="""The format used to serialize query results. If not specified, defaults to `ARROW`.
""",
)
@click.pass_obj
def sql_queries_sql_query_op_execute(
    client: FoundryClient,
    query: str,
    fallback_branch_ids: typing.Optional[str],
    serialization_format: typing.Optional[typing.Literal["ARROW", "CSV"]],
):
    """
    Executes a new query. Only the user that invoked the query can operate on the query. The size of query
    results are limited by default to 1 million rows. Contact your Palantir representative to discuss limit
    increases.

    """
    result = client.sql_queries.SqlQuery.execute(
        query=query,
        fallback_branch_ids=(
            None if fallback_branch_ids is None else json.loads(fallback_branch_ids)
        ),
        serialization_format=serialization_format,
    )
    click.echo(repr(result))


@sql_queries_sql_query.command("execute_ontology")
@click.option(
    "--query",
    type=str,
    required=True,
    help="""The SQL query to execute.
""",
)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to execute the query against. If not specified, the default (main) branch is used.
""",
)
@click.option(
    "--dry_run",
    type=bool,
    required=False,
    help="""If true, parse and validate the query without executing it. Defaults to false.
""",
)
@click.option(
    "--ontology_identifier",
    type=str,
    required=False,
    help="""Either an ontology RID or an ontology API name.
""",
)
@click.option(
    "--parameters",
    type=str,
    required=False,
    help="""Parameters for the SQL query. Can be either unnamed positional parameters
or a named parameter mapping.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--row_limit",
    type=int,
    required=False,
    help="""Maximum number of rows to return.
""",
)
@click.option(
    "--scenario_rid",
    type=str,
    required=False,
    help="""The scenario to evaluate the query against. If not specified, no scenario is applied.
""",
)
@click.option(
    "--table_providers",
    type=str,
    required=False,
    help="""Map of table providers, requires ontologyIdentifier to be provided otherwise it will throw.
""",
)
@click.pass_obj
def sql_queries_sql_query_op_execute_ontology(
    client: FoundryClient,
    query: str,
    branch: typing.Optional[str],
    dry_run: typing.Optional[bool],
    ontology_identifier: typing.Optional[str],
    parameters: typing.Optional[str],
    preview: typing.Optional[bool],
    row_limit: typing.Optional[int],
    scenario_rid: typing.Optional[str],
    table_providers: typing.Optional[str],
):
    """
    Executes a SQL query against the Ontology. Results are returned synchronously in
    [Apache Arrow](https://arrow.apache.org/) format.

    """
    result = client.sql_queries.SqlQuery.execute_ontology(
        query=query,
        branch=branch,
        dry_run=dry_run,
        ontology_identifier=ontology_identifier,
        parameters=None if parameters is None else json.loads(parameters),
        preview=preview,
        row_limit=row_limit,
        scenario_rid=scenario_rid,
        table_providers=None if table_providers is None else json.loads(table_providers),
    )
    click.echo(result)


@sql_queries_sql_query.command("get_results")
@click.argument("sql_query_id", type=str, required=True)
@click.pass_obj
def sql_queries_sql_query_op_get_results(
    client: FoundryClient,
    sql_query_id: str,
):
    """
    Gets the results of a query. Results are returned in the `serializationFormat` specified at execute time
    (defaulting to [Apache Arrow](https://arrow.apache.org/) if no format is provided).

    This endpoint implements long polling and requests will time out after one minute. They can be safely
    retried while the query is still running.

    """
    result = client.sql_queries.SqlQuery.get_results(
        sql_query_id=sql_query_id,
    )
    click.echo(result)


@sql_queries_sql_query.command("get_status")
@click.argument("sql_query_id", type=str, required=True)
@click.pass_obj
def sql_queries_sql_query_op_get_status(
    client: FoundryClient,
    sql_query_id: str,
):
    """
    Gets the status of a query.

    """
    result = client.sql_queries.SqlQuery.get_status(
        sql_query_id=sql_query_id,
    )
    click.echo(repr(result))


@cli.group("streams")
def streams():
    pass


@streams.group("dataset")
def streams_dataset():
    pass


@streams_dataset.command("create")
@click.option("--name", type=str, required=True, help="""""")
@click.option("--parent_folder_rid", type=str, required=True, help="""""")
@click.option(
    "--schema",
    type=str,
    required=True,
    help="""The Foundry schema to apply to the new stream.
""",
)
@click.option(
    "--branch_name",
    type=str,
    required=False,
    help="""The branch to create the initial stream on. If not specified, the default branch will be used
('master' for most enrollments).
""",
)
@click.option(
    "--compressed",
    type=bool,
    required=False,
    help="""Whether or not compression is enabled for the stream. Defaults to false.
""",
)
@click.option(
    "--partitions_count",
    type=int,
    required=False,
    help="""The number of partitions for the Foundry stream.

Generally, each partition can handle about 5 mb/s of data, so for higher volume streams, more partitions
are recommended.

If not specified, 1 partition is used.

This value cannot be changed later.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--stream_type",
    type=click.Choice(["LOW_LATENCY", "HIGH_THROUGHPUT"]),
    required=False,
    help="""A conceptual representation of the expected shape of the data for a stream. HIGH_THROUGHPUT and
LOW_LATENCY are not compatible with each other. Defaults to LOW_LATENCY.
""",
)
@click.pass_obj
def streams_dataset_op_create(
    client: FoundryClient,
    name: str,
    parent_folder_rid: str,
    schema: str,
    branch_name: typing.Optional[str],
    compressed: typing.Optional[bool],
    partitions_count: typing.Optional[int],
    preview: typing.Optional[bool],
    stream_type: typing.Optional[typing.Literal["LOW_LATENCY", "HIGH_THROUGHPUT"]],
):
    """
    Creates a streaming dataset with a stream on the specified branch, or if no branch is specified, on the
    default branch ('master' for most enrollments). For more information on streaming datasets, refer to the
    [streams](https://palantir.com/docs/foundry/data-integration/streams/) user documentation.

    """
    result = client.streams.Dataset.create(
        name=name,
        parent_folder_rid=parent_folder_rid,
        schema=json.loads(schema),
        branch_name=branch_name,
        compressed=compressed,
        partitions_count=partitions_count,
        preview=preview,
        stream_type=stream_type,
    )
    click.echo(repr(result))


@streams_dataset.group("stream")
def streams_dataset_stream():
    pass


@streams_dataset_stream.command("create")
@click.argument("dataset_rid", type=str, required=True)
@click.option("--branch_name", type=str, required=True, help="""""")
@click.option("--schema", type=str, required=True, help="""The Foundry schema for this stream.""")
@click.option(
    "--compressed",
    type=bool,
    required=False,
    help="""Whether or not compression is enabled for the stream. Defaults to false.
""",
)
@click.option(
    "--partitions_count",
    type=int,
    required=False,
    help="""The number of partitions for the Foundry stream. Defaults to 1.

Generally, each partition can handle about 5 mb/s of data, so for higher volume streams, more partitions
are recommended.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--stream_type",
    type=click.Choice(["LOW_LATENCY", "HIGH_THROUGHPUT"]),
    required=False,
    help="""A conceptual representation of the expected shape of the data for a stream. HIGH_THROUGHPUT and
LOW_LATENCY are not compatible with each other. Defaults to LOW_LATENCY.
""",
)
@click.pass_obj
def streams_dataset_stream_op_create(
    client: FoundryClient,
    dataset_rid: str,
    branch_name: str,
    schema: str,
    compressed: typing.Optional[bool],
    partitions_count: typing.Optional[int],
    preview: typing.Optional[bool],
    stream_type: typing.Optional[typing.Literal["LOW_LATENCY", "HIGH_THROUGHPUT"]],
):
    """
    Creates a new branch on the backing streaming dataset, and creates a new stream on that branch.

    """
    result = client.streams.Dataset.Stream.create(
        dataset_rid=dataset_rid,
        branch_name=branch_name,
        schema=json.loads(schema),
        compressed=compressed,
        partitions_count=partitions_count,
        preview=preview,
        stream_type=stream_type,
    )
    click.echo(repr(result))


@streams_dataset_stream.command("get")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("stream_branch_name", type=str, required=True)
@click.pass_obj
def streams_dataset_stream_op_get(
    client: FoundryClient,
    dataset_rid: str,
    stream_branch_name: str,
):
    """
    Get a stream by its branch name. If the branch does not exist, there is no stream on that branch, or the
    user does not have permission to access the stream, a 404 error will be returned.

    """
    result = client.streams.Dataset.Stream.get(
        dataset_rid=dataset_rid,
        stream_branch_name=stream_branch_name,
    )
    click.echo(repr(result))


@streams_dataset_stream.command("get_end_offsets")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("stream_branch_name", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--view_rid",
    type=str,
    required=False,
    help="""If provided, this endpoint will only read from the stream corresponding to the specified view RID. If
not provided, this endpoint will read from the latest stream on the branch.

Providing this value is an advanced configuration, to be used when additional control over the
underlying streaming data structures is needed.
""",
)
@click.pass_obj
def streams_dataset_stream_op_get_end_offsets(
    client: FoundryClient,
    dataset_rid: str,
    stream_branch_name: str,
    preview: typing.Optional[bool],
    view_rid: typing.Optional[str],
):
    """
    Get the end offsets for all partitions of a stream. The end offset is the offset of the next record that will be written to the partition.

    """
    result = client.streams.Dataset.Stream.get_end_offsets(
        dataset_rid=dataset_rid,
        stream_branch_name=stream_branch_name,
        preview=preview,
        view_rid=view_rid,
    )
    click.echo(repr(result))


@streams_dataset_stream.command("get_records")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("stream_branch_name", type=str, required=True)
@click.option(
    "--limit",
    type=int,
    required=True,
    help="""The total number of records to be retrieved. The response may contain fewer records than requested depending on number
of records in the partition and server-defined limits.
""",
)
@click.option(
    "--partition_id",
    type=str,
    required=True,
    help="""The ID of the partition to retrieve records from.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--start_offset",
    type=int,
    required=False,
    help="""The inclusive beginning of the range to be retrieved. Leave empty when reading from the beginning of the partition.
""",
)
@click.option(
    "--view_rid",
    type=str,
    required=False,
    help="""If provided, this endpoint will only read from the stream corresponding to the specified view RID. If
not provided, this endpoint will read from the latest stream on the branch.

Providing this value is an advanced configuration, to be used when additional control over the
underlying streaming data structures is needed.
""",
)
@click.pass_obj
def streams_dataset_stream_op_get_records(
    client: FoundryClient,
    dataset_rid: str,
    stream_branch_name: str,
    limit: int,
    partition_id: str,
    preview: typing.Optional[bool],
    start_offset: typing.Optional[int],
    view_rid: typing.Optional[str],
):
    """
    Get a batch of records from a stream for a given partition. Offsets are ordered from [0, inf) but may be sparse (e.g.: 0, 2, 3, 5).
    Binary field values are returned as base64-encoded strings. Decode them to retrieve the original bytes.

    """
    result = client.streams.Dataset.Stream.get_records(
        dataset_rid=dataset_rid,
        stream_branch_name=stream_branch_name,
        limit=limit,
        partition_id=partition_id,
        preview=preview,
        start_offset=start_offset,
        view_rid=view_rid,
    )
    click.echo(repr(result))


@streams_dataset_stream.command("publish_binary_record")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("stream_branch_name", type=str, required=True)
@click.argument("body", type=click.File("rb"), required=True)
@click.option(
    "--view_rid",
    type=str,
    required=False,
    help="""If provided, this endpoint will only write to the stream corresponding to the specified view RID. If
not provided, this endpoint will write to the latest stream on the branch.

Providing this value is an advanced configuration, to be used when additional control over the
underlying streaming data structures is needed.
""",
)
@click.pass_obj
def streams_dataset_stream_op_publish_binary_record(
    client: FoundryClient,
    dataset_rid: str,
    stream_branch_name: str,
    body: io.BufferedReader,
    view_rid: typing.Optional[str],
):
    """
    Publish a single binary record to the stream. The stream's schema must be a single binary field.

    """
    result = client.streams.Dataset.Stream.publish_binary_record(
        dataset_rid=dataset_rid,
        stream_branch_name=stream_branch_name,
        body=body.read(),
        view_rid=view_rid,
    )
    click.echo(repr(result))


@streams_dataset_stream.command("publish_record")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("stream_branch_name", type=str, required=True)
@click.option(
    "--record",
    type=str,
    required=True,
    help="""The record to publish to the stream. Timestamp fields used as stream keys must use Unix epoch
milliseconds.
""",
)
@click.option(
    "--view_rid",
    type=str,
    required=False,
    help="""If provided, this endpoint will only write to the stream corresponding to the specified view RID. If
not provided, this endpoint will write the latest stream on the branch.

Providing this value is an advanced configuration, to be used when additional control over the
underlying streaming data structures is needed.
""",
)
@click.pass_obj
def streams_dataset_stream_op_publish_record(
    client: FoundryClient,
    dataset_rid: str,
    stream_branch_name: str,
    record: str,
    view_rid: typing.Optional[str],
):
    """
    Publish a single record to the stream. The record will be validated against the stream's schema, and
    rejected if it is invalid.

    """
    result = client.streams.Dataset.Stream.publish_record(
        dataset_rid=dataset_rid,
        stream_branch_name=stream_branch_name,
        record=json.loads(record),
        view_rid=view_rid,
    )
    click.echo(repr(result))


@streams_dataset_stream.command("publish_records")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("stream_branch_name", type=str, required=True)
@click.option(
    "--records",
    type=str,
    required=True,
    help="""The records to publish to the stream. Timestamp fields used as stream keys must use Unix epoch
milliseconds.
""",
)
@click.option(
    "--view_rid",
    type=str,
    required=False,
    help="""If provided, this endpoint will only write to the stream corresponding to the specified view RID. If
not provided, this endpoint will write to the latest stream on the branch.

Providing this value is an advanced configuration, to be used when additional control over the
underlying streaming data structures is needed.
""",
)
@click.pass_obj
def streams_dataset_stream_op_publish_records(
    client: FoundryClient,
    dataset_rid: str,
    stream_branch_name: str,
    records: str,
    view_rid: typing.Optional[str],
):
    """
    Publish a batch of records to the stream. The records will be validated against the stream's schema, and
    the batch will be rejected if one or more of the records are invalid.

    """
    result = client.streams.Dataset.Stream.publish_records(
        dataset_rid=dataset_rid,
        stream_branch_name=stream_branch_name,
        records=json.loads(records),
        view_rid=view_rid,
    )
    click.echo(repr(result))


@streams_dataset_stream.command("reset")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("stream_branch_name", type=str, required=True)
@click.option(
    "--compressed",
    type=bool,
    required=False,
    help="""Whether or not compression is enabled for the stream.

If omitted, the compression setting of the existing stream on the branch will be used.
""",
)
@click.option(
    "--partitions_count",
    type=int,
    required=False,
    help="""The number of partitions for the Foundry stream.
Generally, each partition can handle about 5 mb/s of data, so for higher volume streams, more partitions
are recommended.

If omitted, the partitions count of the existing stream on the branch will be used.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--schema",
    type=str,
    required=False,
    help="""The Foundry schema to apply to the new stream. 

If omitted, the schema of the existing stream on the branch will be used.
""",
)
@click.option(
    "--stream_type",
    type=click.Choice(["LOW_LATENCY", "HIGH_THROUGHPUT"]),
    required=False,
    help="""A conceptual representation of the expected shape of the data for a stream. HIGH_THROUGHPUT and
LOW_LATENCY are not compatible with each other. Defaults to LOW_LATENCY.

If omitted, the stream type of the existing stream on the branch will be used.
""",
)
@click.pass_obj
def streams_dataset_stream_op_reset(
    client: FoundryClient,
    dataset_rid: str,
    stream_branch_name: str,
    compressed: typing.Optional[bool],
    partitions_count: typing.Optional[int],
    preview: typing.Optional[bool],
    schema: typing.Optional[str],
    stream_type: typing.Optional[typing.Literal["LOW_LATENCY", "HIGH_THROUGHPUT"]],
):
    """
    Reset the stream on the given dataset branch, clearing the existing records and allowing new configurations
    to be applied.

    To change the stream settings without clearing the records, update the stream settings in-platform.

    This will create a new stream view (as seen by the change of the `viewRid` on the branch),
    which will be the new stream view that will be written to for the branch.

    """
    result = client.streams.Dataset.Stream.reset(
        dataset_rid=dataset_rid,
        stream_branch_name=stream_branch_name,
        compressed=compressed,
        partitions_count=partitions_count,
        preview=preview,
        schema=None if schema is None else json.loads(schema),
        stream_type=stream_type,
    )
    click.echo(repr(result))


@streams_dataset_stream.group("subscriber")
def streams_dataset_stream_subscriber():
    pass


@streams_dataset_stream_subscriber.command("commit_offsets")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("stream_branch_name", type=str, required=True)
@click.argument("subscriber_subscriber_id", type=str, required=True)
@click.option(
    "--offsets",
    type=str,
    required=True,
    help="""The last processed offset for each partition. The server will store these as
read positions (offset + 1), so the next read starts after the committed offset.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--view_rid",
    type=str,
    required=False,
    help="""The view RID to commit offsets for. If not provided, uses the latest view for the
dataset/branch.
""",
)
@click.pass_obj
def streams_dataset_stream_subscriber_op_commit_offsets(
    client: FoundryClient,
    dataset_rid: str,
    stream_branch_name: str,
    subscriber_subscriber_id: str,
    offsets: str,
    preview: typing.Optional[bool],
    view_rid: typing.Optional[str],
):
    """
    Explicitly commit offsets for a subscriber. Required when `autoCommit` is false.

    Pass the last offset you processed for each partition.

    For example, if you processed a record at offset 50, commit `{"0": 50}` and the next
    read from partition "0" will start at offset 51.

    """
    result = client.streams.Dataset.Stream.Subscriber.commit_offsets(
        dataset_rid=dataset_rid,
        stream_branch_name=stream_branch_name,
        subscriber_subscriber_id=subscriber_subscriber_id,
        offsets=json.loads(offsets),
        preview=preview,
        view_rid=view_rid,
    )
    click.echo(repr(result))


@streams_dataset_stream_subscriber.command("create")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("stream_branch_name", type=str, required=True)
@click.option("--subscriber_id", type=str, required=True, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--read_position",
    type=str,
    required=False,
    help="""Where to start reading from. Defaults to `earliest` if not specified.

The `readPosition` determines where the subscriber will start reading:
- `earliest`: Start from the beginning of each partition (offset 0). Use this to process
  all historical data.
- `latest`: Start from the current end of each partition. Use this to skip historical data
  and only process new records arriving after registration.
- `specific`: Start from explicit offsets for each partition. Use this to resume from a
  known checkpoint.
""",
)
@click.pass_obj
def streams_dataset_stream_subscriber_op_create(
    client: FoundryClient,
    dataset_rid: str,
    stream_branch_name: str,
    subscriber_id: str,
    preview: typing.Optional[bool],
    read_position: typing.Optional[str],
):
    """
    Register a new subscriber for a stream. Subscribers maintain server-side offset tracking,
    allowing reliable consumption without client-side state management.

    If a subscriber with the same ID already exists for this stream, the existing registration
    is returned. If a subscriber with the same ID exists for a different stream, an error is returned.

    """
    result = client.streams.Dataset.Stream.Subscriber.create(
        dataset_rid=dataset_rid,
        stream_branch_name=stream_branch_name,
        subscriber_id=subscriber_id,
        preview=preview,
        read_position=None if read_position is None else json.loads(read_position),
    )
    click.echo(repr(result))


@streams_dataset_stream_subscriber.command("delete")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("stream_branch_name", type=str, required=True)
@click.argument("subscriber_subscriber_id", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def streams_dataset_stream_subscriber_op_delete(
    client: FoundryClient,
    dataset_rid: str,
    stream_branch_name: str,
    subscriber_subscriber_id: str,
    preview: typing.Optional[bool],
):
    """
    Delete a subscriber and all its committed offset state. After deletion, the subscriber ID
    can be reused to create a new subscriber.

    """
    result = client.streams.Dataset.Stream.Subscriber.delete(
        dataset_rid=dataset_rid,
        stream_branch_name=stream_branch_name,
        subscriber_subscriber_id=subscriber_subscriber_id,
        preview=preview,
    )
    click.echo(repr(result))


@streams_dataset_stream_subscriber.command("get_read_position")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("stream_branch_name", type=str, required=True)
@click.argument("subscriber_subscriber_id", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--view_rid",
    type=str,
    required=False,
    help="""The view RID to get positions for. If not provided, uses the latest view for the
dataset/branch.
""",
)
@click.pass_obj
def streams_dataset_stream_subscriber_op_get_read_position(
    client: FoundryClient,
    dataset_rid: str,
    stream_branch_name: str,
    subscriber_subscriber_id: str,
    preview: typing.Optional[bool],
    view_rid: typing.Optional[str],
):
    """
    Get the current read position for a subscriber. Returns the offset per partition where the next read
    will begin.

    """
    result = client.streams.Dataset.Stream.Subscriber.get_read_position(
        dataset_rid=dataset_rid,
        stream_branch_name=stream_branch_name,
        subscriber_subscriber_id=subscriber_subscriber_id,
        preview=preview,
        view_rid=view_rid,
    )
    click.echo(repr(result))


@streams_dataset_stream_subscriber.command("read_records")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("stream_branch_name", type=str, required=True)
@click.argument("subscriber_subscriber_id", type=str, required=True)
@click.option(
    "--auto_commit",
    type=bool,
    required=False,
    help="""If true, the read position is automatically committed after reading records.
The committed position will be the offset after the last record read.
If false, you must call the `commitOffsets` endpoint to commit offsets.
Defaults to false.
""",
)
@click.option(
    "--limit",
    type=int,
    required=False,
    help="""Maximum number of records to return across all partitions. Defaults to 100, max 1000. If a value 
greater than 1000 is requested, only 1000 records will be returned.
""",
)
@click.option(
    "--partition_ids",
    type=str,
    required=False,
    help="""If specified, only read from these partitions. Otherwise, read from all partitions.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--view_rid",
    type=str,
    required=False,
    help="""The view RID to read from. If not provided, reads from the latest view for the
dataset/branch.
""",
)
@click.pass_obj
def streams_dataset_stream_subscriber_op_read_records(
    client: FoundryClient,
    dataset_rid: str,
    stream_branch_name: str,
    subscriber_subscriber_id: str,
    auto_commit: typing.Optional[bool],
    limit: typing.Optional[int],
    partition_ids: typing.Optional[str],
    preview: typing.Optional[bool],
    view_rid: typing.Optional[str],
):
    """
    Fetch records for a subscriber starting from their committed offset. Returns records
    grouped by partition.

    If `autoCommit` is true, offsets are automatically committed after the records are
    fetched, so the next read will start from where this one left off.

    If `autoCommit` is false, you must call `commitOffsets` to update the read position.
    Use manual commits for at-least-once processing where you need to ensure records are
    processed before acknowledging them.

    """
    result = client.streams.Dataset.Stream.Subscriber.read_records(
        dataset_rid=dataset_rid,
        stream_branch_name=stream_branch_name,
        subscriber_subscriber_id=subscriber_subscriber_id,
        auto_commit=auto_commit,
        limit=limit,
        partition_ids=None if partition_ids is None else json.loads(partition_ids),
        preview=preview,
        view_rid=view_rid,
    )
    click.echo(repr(result))


@streams_dataset_stream_subscriber.command("reset_offsets")
@click.argument("dataset_rid", type=str, required=True)
@click.argument("stream_branch_name", type=str, required=True)
@click.argument("subscriber_subscriber_id", type=str, required=True)
@click.option(
    "--position",
    type=str,
    required=True,
    help="""The position to reset offsets to.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def streams_dataset_stream_subscriber_op_reset_offsets(
    client: FoundryClient,
    dataset_rid: str,
    stream_branch_name: str,
    subscriber_subscriber_id: str,
    position: str,
    preview: typing.Optional[bool],
):
    """
    Reset subscriber offsets to a specific position. Use this to replay data from the
    beginning, skip to the latest records, or jump to specific offsets.

    The `position` parameter determines where reading will resume:
    - `earliest`: Reset to the beginning of each partition (offset 0)
    - `latest`: Reset to the current end of each partition
    - `specific`: Reset to explicit offsets for each partition

    """
    result = client.streams.Dataset.Stream.Subscriber.reset_offsets(
        dataset_rid=dataset_rid,
        stream_branch_name=stream_branch_name,
        subscriber_subscriber_id=subscriber_subscriber_id,
        position=json.loads(position),
        preview=preview,
    )
    click.echo(repr(result))


@cli.group("third_party_applications")
def third_party_applications():
    pass


@third_party_applications.group("third_party_application")
def third_party_applications_third_party_application():
    pass


@third_party_applications_third_party_application.command("get")
@click.argument("third_party_application_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def third_party_applications_third_party_application_op_get(
    client: FoundryClient,
    third_party_application_rid: str,
    preview: typing.Optional[bool],
):
    """
    Get the ThirdPartyApplication with the specified rid.
    """
    result = client.third_party_applications.ThirdPartyApplication.get(
        third_party_application_rid=third_party_application_rid,
        preview=preview,
    )
    click.echo(repr(result))


@third_party_applications_third_party_application.group("website")
def third_party_applications_third_party_application_website():
    pass


@third_party_applications_third_party_application_website.command("deploy")
@click.argument("third_party_application_rid", type=str, required=True)
@click.option("--version", type=str, required=True, help="""""")
@click.pass_obj
def third_party_applications_third_party_application_website_op_deploy(
    client: FoundryClient,
    third_party_application_rid: str,
    version: str,
):
    """
    Deploy a version of the Website.
    """
    result = client.third_party_applications.ThirdPartyApplication.Website.deploy(
        third_party_application_rid=third_party_application_rid,
        version=version,
    )
    click.echo(repr(result))


@third_party_applications_third_party_application_website.command("get")
@click.argument("third_party_application_rid", type=str, required=True)
@click.pass_obj
def third_party_applications_third_party_application_website_op_get(
    client: FoundryClient,
    third_party_application_rid: str,
):
    """
    Get the Website.
    """
    result = client.third_party_applications.ThirdPartyApplication.Website.get(
        third_party_application_rid=third_party_application_rid,
    )
    click.echo(repr(result))


@third_party_applications_third_party_application_website.command("undeploy")
@click.argument("third_party_application_rid", type=str, required=True)
@click.pass_obj
def third_party_applications_third_party_application_website_op_undeploy(
    client: FoundryClient,
    third_party_application_rid: str,
):
    """
    Remove the currently deployed version of the Website.
    """
    result = client.third_party_applications.ThirdPartyApplication.Website.undeploy(
        third_party_application_rid=third_party_application_rid,
    )
    click.echo(repr(result))


@third_party_applications_third_party_application_website.group("version")
def third_party_applications_third_party_application_website_version():
    pass


@third_party_applications_third_party_application_website_version.command("delete")
@click.argument("third_party_application_rid", type=str, required=True)
@click.argument("version_version", type=str, required=True)
@click.pass_obj
def third_party_applications_third_party_application_website_version_op_delete(
    client: FoundryClient,
    third_party_application_rid: str,
    version_version: str,
):
    """
    Delete the Version with the specified version.
    """
    result = client.third_party_applications.ThirdPartyApplication.Website.Version.delete(
        third_party_application_rid=third_party_application_rid,
        version_version=version_version,
    )
    click.echo(repr(result))


@third_party_applications_third_party_application_website_version.command("get")
@click.argument("third_party_application_rid", type=str, required=True)
@click.argument("version_version", type=str, required=True)
@click.pass_obj
def third_party_applications_third_party_application_website_version_op_get(
    client: FoundryClient,
    third_party_application_rid: str,
    version_version: str,
):
    """
    Get the Version with the specified version.
    """
    result = client.third_party_applications.ThirdPartyApplication.Website.Version.get(
        third_party_application_rid=third_party_application_rid,
        version_version=version_version,
    )
    click.echo(repr(result))


@third_party_applications_third_party_application_website_version.command("list")
@click.argument("third_party_application_rid", type=str, required=True)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.pass_obj
def third_party_applications_third_party_application_website_version_op_list(
    client: FoundryClient,
    third_party_application_rid: str,
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
):
    """
    Lists all Versions.

    This is a paged endpoint. Each page may be smaller or larger than the requested page size. However, it is guaranteed that if there are more results available, the `nextPageToken` field will be populated. To get the next page, make the same request again, but set the value of the `pageToken` query parameter to be value of the `nextPageToken` value of the previous response. If there is no `nextPageToken` field in the response, you are on the last page.
    """
    result = client.third_party_applications.ThirdPartyApplication.Website.Version.list(
        third_party_application_rid=third_party_application_rid,
        page_size=page_size,
        page_token=page_token,
    )
    click.echo(repr(result))


@third_party_applications_third_party_application_website_version.command("upload")
@click.argument("third_party_application_rid", type=str, required=True)
@click.argument("body", type=click.File("rb"), required=True)
@click.option("--version", type=str, required=True, help="""""")
@click.pass_obj
def third_party_applications_third_party_application_website_version_op_upload(
    client: FoundryClient,
    third_party_application_rid: str,
    body: io.BufferedReader,
    version: str,
):
    """
    Upload a new version of the Website.
    """
    result = client.third_party_applications.ThirdPartyApplication.Website.Version.upload(
        third_party_application_rid=third_party_application_rid,
        body=body.read(),
        version=version,
    )
    click.echo(repr(result))


@third_party_applications_third_party_application_website_version.command("upload_snapshot")
@click.argument("third_party_application_rid", type=str, required=True)
@click.argument("body", type=click.File("rb"), required=True)
@click.option("--version", type=str, required=True, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.option(
    "--snapshot_identifier",
    type=str,
    required=False,
    help="""The identifier of the snapshot. If the identifier follows the format
`foundry.v1@<repositoryRid>@<pullRequestRid>@<commitHash>`, PR preview for such identifier will be
accessible from foundry code repositories.
""",
)
@click.pass_obj
def third_party_applications_third_party_application_website_version_op_upload_snapshot(
    client: FoundryClient,
    third_party_application_rid: str,
    body: io.BufferedReader,
    version: str,
    preview: typing.Optional[bool],
    snapshot_identifier: typing.Optional[str],
):
    """
    Upload a snapshot version of the Website. Snapshot versions are automatically deleted after two days.

    """
    result = client.third_party_applications.ThirdPartyApplication.Website.Version.upload_snapshot(
        third_party_application_rid=third_party_application_rid,
        body=body.read(),
        version=version,
        preview=preview,
        snapshot_identifier=snapshot_identifier,
    )
    click.echo(repr(result))


@cli.group("widgets")
def widgets():
    pass


@widgets.group("widget_set")
def widgets_widget_set():
    pass


@widgets_widget_set.command("get")
@click.argument("widget_set_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def widgets_widget_set_op_get(
    client: FoundryClient,
    widget_set_rid: str,
    preview: typing.Optional[bool],
):
    """
    Get the WidgetSet with the specified rid.
    """
    result = client.widgets.WidgetSet.get(
        widget_set_rid=widget_set_rid,
        preview=preview,
    )
    click.echo(repr(result))


@widgets_widget_set.group("release")
def widgets_widget_set_release():
    pass


@widgets_widget_set_release.command("delete")
@click.argument("widget_set_rid", type=str, required=True)
@click.argument("release_version", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def widgets_widget_set_release_op_delete(
    client: FoundryClient,
    widget_set_rid: str,
    release_version: str,
    preview: typing.Optional[bool],
):
    """
    Delete the Release with the specified version.
    """
    result = client.widgets.WidgetSet.Release.delete(
        widget_set_rid=widget_set_rid,
        release_version=release_version,
        preview=preview,
    )
    click.echo(repr(result))


@widgets_widget_set_release.command("get")
@click.argument("widget_set_rid", type=str, required=True)
@click.argument("release_version", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def widgets_widget_set_release_op_get(
    client: FoundryClient,
    widget_set_rid: str,
    release_version: str,
    preview: typing.Optional[bool],
):
    """
    Get the Release with the specified version.
    """
    result = client.widgets.WidgetSet.Release.get(
        widget_set_rid=widget_set_rid,
        release_version=release_version,
        preview=preview,
    )
    click.echo(repr(result))


@widgets_widget_set_release.command("list")
@click.argument("widget_set_rid", type=str, required=True)
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to list releases from, specified as either its RID or dataset branch identifier.
If omitted, lists releases from the default branch.
""",
)
@click.option(
    "--page_size", type=int, required=False, help="""The page size to use for the endpoint."""
)
@click.option(
    "--page_token",
    type=str,
    required=False,
    help="""The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def widgets_widget_set_release_op_list(
    client: FoundryClient,
    widget_set_rid: str,
    branch: typing.Optional[str],
    page_size: typing.Optional[int],
    page_token: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Lists all Releases.

    This is a paged endpoint. Each page may be smaller or larger than the requested page size. However, it is guaranteed that if there are more results available, the `nextPageToken` field will be populated. To get the next page, make the same request again, but set the value of the `pageToken` query parameter to be value of the `nextPageToken` value of the previous response. If there is no `nextPageToken` field in the response, you are on the last page.
    """
    result = client.widgets.WidgetSet.Release.list(
        widget_set_rid=widget_set_rid,
        branch=branch,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
    )
    click.echo(repr(result))


@widgets.group("repository")
def widgets_repository():
    pass


@widgets_repository.command("get")
@click.argument("repository_rid", type=str, required=True)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def widgets_repository_op_get(
    client: FoundryClient,
    repository_rid: str,
    preview: typing.Optional[bool],
):
    """
    Get the Repository with the specified rid.
    """
    result = client.widgets.Repository.get(
        repository_rid=repository_rid,
        preview=preview,
    )
    click.echo(repr(result))


@widgets_repository.command("publish")
@click.argument("repository_rid", type=str, required=True)
@click.argument("body", type=click.File("rb"), required=True)
@click.option("--repository_version", type=str, required=True, help="""""")
@click.option(
    "--branch",
    type=str,
    required=False,
    help="""The Foundry branch to publish the release on, specified as either its RID or dataset branch identifier.
If omitted, publishes the release on the default branch.
""",
)
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def widgets_repository_op_publish(
    client: FoundryClient,
    repository_rid: str,
    body: io.BufferedReader,
    repository_version: str,
    branch: typing.Optional[str],
    preview: typing.Optional[bool],
):
    """
    Publish a new release of a widget set.
    """
    result = client.widgets.Repository.publish(
        repository_rid=repository_rid,
        body=body.read(),
        repository_version=repository_version,
        branch=branch,
        preview=preview,
    )
    click.echo(repr(result))


@widgets.group("dev_mode_settings_v2")
def widgets_dev_mode_settings_v2():
    pass


@widgets_dev_mode_settings_v2.command("enable")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def widgets_dev_mode_settings_v2_op_enable(
    client: FoundryClient,
    preview: typing.Optional[bool],
):
    """
    Enable dev mode for the user associated with the provided token.
    """
    result = client.widgets.DevModeSettingsV2.enable(
        preview=preview,
    )
    click.echo(repr(result))


@widgets_dev_mode_settings_v2.command("set_widget_set_manifest")
@click.option("--manifest", type=str, required=True, help="""""")
@click.option("--widget_set_rid", type=str, required=True, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def widgets_dev_mode_settings_v2_op_set_widget_set_manifest(
    client: FoundryClient,
    manifest: str,
    widget_set_rid: str,
    preview: typing.Optional[bool],
):
    """
    Set the dev mode settings for the given widget set using the manifest format.
    The request body is a dev settings manifest JSON object with the following
    structure:

      {
        "manifestVersion": "1.0.0",
        "devSettings": {
          "baseHref": "...",
          "widgets": { ... },
          "inputSpec": { ... }
        }
      }

    See https://github.com/palantir/osdk-ts for the widget library API types for the
    dev settings manifest.

    """
    result = client.widgets.DevModeSettingsV2.set_widget_set_manifest(
        manifest=json.loads(manifest),
        widget_set_rid=widget_set_rid,
        preview=preview,
    )
    click.echo(repr(result))


@widgets.group("dev_mode_settings")
def widgets_dev_mode_settings():
    pass


@widgets_dev_mode_settings.command("enable")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def widgets_dev_mode_settings_op_enable(
    client: FoundryClient,
    preview: typing.Optional[bool],
):
    """
    Enable dev mode for the user associated with the provided token.
    """
    result = client.widgets.DevModeSettings.enable(
        preview=preview,
    )
    click.echo(repr(result))


@widgets_dev_mode_settings.command("set_widget_set_by_id")
@click.option("--settings", type=str, required=True, help="""""")
@click.option("--widget_set_rid", type=str, required=True, help="""""")
@click.option(
    "--preview", type=bool, required=False, help="""Enables the use of preview functionality."""
)
@click.pass_obj
def widgets_dev_mode_settings_op_set_widget_set_by_id(
    client: FoundryClient,
    settings: str,
    widget_set_rid: str,
    preview: typing.Optional[bool],
):
    """
    Set the dev mode settings for the given widget set for the user associated with the
    provided token. Uses widget IDs to identify widgets within the set.

    """
    result = client.widgets.DevModeSettings.set_widget_set_by_id(
        settings=json.loads(settings),
        widget_set_rid=widget_set_rid,
        preview=preview,
    )
    click.echo(repr(result))


if __name__ == "__main__":
    cli()
