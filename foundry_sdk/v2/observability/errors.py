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

from foundry_sdk import _errors as errors
from foundry_sdk.v2.filesystem import models as filesystem_models


class GlobalSearchDisabledParameters(typing_extensions.TypedDict):
    """
    Global log search is not available in this environment. A `traceOwningRid` must
    be provided when searching logs.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class GlobalSearchDisabled(errors.BadRequestError):
    name: typing.Literal["GlobalSearchDisabled"]
    parameters: GlobalSearchDisabledParameters
    error_instance_id: str


class InvalidExecutionFilterParameters(typing_extensions.TypedDict):
    """
    The provided execution filter is invalid. This may be due to missing required fields
    or other malformed filter parameters.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class InvalidExecutionFilter(errors.BadRequestError):
    name: typing.Literal["InvalidExecutionFilter"]
    parameters: InvalidExecutionFilterParameters
    error_instance_id: str


class InvalidSearchLogsFilterParameters(typing_extensions.TypedDict):
    """The provided log search filter is invalid."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    message: str
    """A description of why the filter is invalid."""


@dataclass
class InvalidSearchLogsFilter(errors.BadRequestError):
    name: typing.Literal["InvalidSearchLogsFilter"]
    parameters: InvalidSearchLogsFilterParameters
    error_instance_id: str


class ListExecutionsPermissionDeniedParameters(typing_extensions.TypedDict):
    """The provided token does not have permission to list executions for this resource."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    resourceRid: filesystem_models.ResourceRid


@dataclass
class ListExecutionsPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ListExecutionsPermissionDenied"]
    parameters: ListExecutionsPermissionDeniedParameters
    error_instance_id: str


class ListExecutionsResourcePermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not listExecutions the Resource."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    resourceRid: filesystem_models.ResourceRid
    """The Resource Identifier (RID) of the Foundry resource."""


@dataclass
class ListExecutionsResourcePermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ListExecutionsResourcePermissionDenied"]
    parameters: ListExecutionsResourcePermissionDeniedParameters
    error_instance_id: str


class SearchLogsPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not search the Log."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class SearchLogsPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["SearchLogsPermissionDenied"]
    parameters: SearchLogsPermissionDeniedParameters
    error_instance_id: str


__all__ = [
    "GlobalSearchDisabled",
    "InvalidExecutionFilter",
    "InvalidSearchLogsFilter",
    "ListExecutionsPermissionDenied",
    "ListExecutionsResourcePermissionDenied",
    "SearchLogsPermissionDenied",
]
