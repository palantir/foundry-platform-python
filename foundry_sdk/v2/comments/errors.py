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


class ResourcePermissionDeniedParameters(typing_extensions.TypedDict):
    """The user does not have permission to access the requested resource."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    resourceRid: core.RID


@dataclass
class ResourcePermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ResourcePermissionDenied"]
    parameters: ResourcePermissionDeniedParameters
    error_instance_id: str


class SearchCommentsPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not search the Comment."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class SearchCommentsPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["SearchCommentsPermissionDenied"]
    parameters: SearchCommentsPermissionDeniedParameters
    error_instance_id: str


__all__ = [
    "ResourcePermissionDenied",
    "SearchCommentsPermissionDenied",
]
