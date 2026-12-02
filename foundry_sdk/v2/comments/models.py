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


class Comment(core.ModelBase):
    """Comment"""

    id: CommentId
    """The unique identifier for this comment."""

    text: CommentText
    """The user-entered text content of the comment."""

    user_references: typing.List[core_models.UserId] = pydantic.Field(alias=str("userReferences"))  # type: ignore[literal-required]
    """List of users mentioned in this comment."""

    group_references: typing.List[core_models.GroupId] = pydantic.Field(alias=str("groupReferences"))  # type: ignore[literal-required]
    """List of groups mentioned in this comment."""

    parent_comment_id: typing.Optional[CommentId] = pydantic.Field(alias=str("parentCommentId"), default=None)  # type: ignore[literal-required]
    """If this comment is a reply to another comment, this contains the ID of the parent comment."""

    reactions: typing.List[CommentReaction]
    """List of reactions on this comment."""

    created_by: core_models.CreatedBy = pydantic.Field(alias=str("createdBy"))  # type: ignore[literal-required]
    """The user who created this comment."""

    created_time: core_models.CreatedTime = pydantic.Field(alias=str("createdTime"))  # type: ignore[literal-required]
    """The timestamp when this comment was created."""

    updated_by: core_models.UpdatedBy = pydantic.Field(alias=str("updatedBy"))  # type: ignore[literal-required]
    """The user who last updated this comment."""

    updated_time: core_models.UpdatedTime = pydantic.Field(alias=str("updatedTime"))  # type: ignore[literal-required]
    """The timestamp when this comment was last updated."""


CommentId: typing_extensions.TypeAlias = str
"""The ID of a Comment."""


class CommentReaction(core.ModelBase):
    """A reaction on a comment with the users who made that reaction."""

    type: CommentReactionType
    users: typing.List[core_models.UserId]
    """List of user IDs who reacted with this reaction type."""


CommentReactionType: typing_extensions.TypeAlias = typing.Literal[
    "HEART", "SMILE", "THUMBS_UP", "THUMBS_DOWN", "CONFUSED", "EYES"
]
"""The type of reaction that can be applied to a comment."""


CommentText: typing_extensions.TypeAlias = str
"""The user-entered text content of the comment."""


class SearchCommentsRequest(core.ModelBase):
    """SearchCommentsRequest"""

    resource_rid: core.RID = pydantic.Field(alias=str("resourceRid"))  # type: ignore[literal-required]
    """The RID of the Foundry resource to retrieve comments for (objects, datasets, etc.)."""

    sort_order: typing.Optional[SortOrder] = pydantic.Field(alias=str("sortOrder"), default=None)  # type: ignore[literal-required]
    """The order to sort comments. Defaults to NEWEST_TO_OLDEST."""

    page_size: typing.Optional[core_models.PageSize] = pydantic.Field(alias=str("pageSize"), default=None)  # type: ignore[literal-required]
    """The number of comments to return per page. Defaults to 100, with a maximum of 1000."""

    page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("pageToken"), default=None)  # type: ignore[literal-required]
    """Token for retrieving the next page of results from a previous request."""


class SearchCommentsResponse(core.ModelBase):
    """Paginated response containing comments for a resource."""

    data: typing.List[Comment]
    """The list of comments, sorted according to the requested sort order."""

    next_page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("nextPageToken"), default=None)  # type: ignore[literal-required]
    """Token to retrieve the next page of results, if available."""


SortOrder: typing_extensions.TypeAlias = typing.Literal["OLDEST_TO_NEWEST", "NEWEST_TO_OLDEST"]
"""The order in which comments are sorted."""


core.resolve_forward_references_in_module(__name__)

__all__ = [
    "Comment",
    "CommentId",
    "CommentReaction",
    "CommentReactionType",
    "CommentText",
    "SearchCommentsRequest",
    "SearchCommentsResponse",
    "SortOrder",
]
