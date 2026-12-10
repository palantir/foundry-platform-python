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


class GlobalSearchLogsUnavailableParameters(typing_extensions.TypedDict):
    """Global log search is not available in this environment."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class GlobalSearchLogsUnavailable(errors.BadRequestError):
    name: typing.Literal["GlobalSearchLogsUnavailable"]
    parameters: GlobalSearchLogsUnavailableParameters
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


class SearchLogsFailedParameters(typing_extensions.TypedDict):
    """The log search could not be completed because of an internal search failure."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class SearchLogsFailed(errors.InternalServerError):
    name: typing.Literal["SearchLogsFailed"]
    parameters: SearchLogsFailedParameters
    error_instance_id: str


class SearchLogsInvalidFilterParameters(typing_extensions.TypedDict):
    """The provided log search filter is invalid."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    message: str
    """A description of why the filter is invalid."""


@dataclass
class SearchLogsInvalidFilter(errors.BadRequestError):
    name: typing.Literal["SearchLogsInvalidFilter"]
    parameters: SearchLogsInvalidFilterParameters
    error_instance_id: str


class SearchLogsInvalidScopeParameters(typing_extensions.TypedDict):
    """The provided log search scope is empty, unsupported, or otherwise invalid."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class SearchLogsInvalidScope(errors.BadRequestError):
    name: typing.Literal["SearchLogsInvalidScope"]
    parameters: SearchLogsInvalidScopeParameters
    error_instance_id: str


class SearchLogsInvalidTimeRangeParameters(typing_extensions.TypedDict):
    """The log search start time must be before the end time."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class SearchLogsInvalidTimeRange(errors.BadRequestError):
    name: typing.Literal["SearchLogsInvalidTimeRange"]
    parameters: SearchLogsInvalidTimeRangeParameters
    error_instance_id: str


class SearchLogsPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not search the Log."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class SearchLogsPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["SearchLogsPermissionDenied"]
    parameters: SearchLogsPermissionDeniedParameters
    error_instance_id: str


class SearchLogsQueryTooBroadParameters(typing_extensions.TypedDict):
    """
    The search scope resolved to too many trace-owning resources. Narrow the resource or
    project scope and retry.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    attemptedTraceOwningRids: int
    """Number of trace-owning resource RIDs resolved from the requested scope."""

    maximumTraceOwningRids: int
    """Maximum number of resolved trace-owning resource RIDs allowed."""


@dataclass
class SearchLogsQueryTooBroad(errors.BadRequestError):
    name: typing.Literal["SearchLogsQueryTooBroad"]
    parameters: SearchLogsQueryTooBroadParameters
    error_instance_id: str


class SearchLogsResultTooLargeParameters(typing_extensions.TypedDict):
    """The log search result exceeded the backend byte limit. Narrow the query and retry."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class SearchLogsResultTooLarge(errors.BadRequestError):
    name: typing.Literal["SearchLogsResultTooLarge"]
    parameters: SearchLogsResultTooLargeParameters
    error_instance_id: str


class SearchLogsTimedOutParameters(typing_extensions.TypedDict):
    """The log search did not complete before the request deadline."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class SearchLogsTimedOut(errors.InternalServerError):
    name: typing.Literal["SearchLogsTimedOut"]
    parameters: SearchLogsTimedOutParameters
    error_instance_id: str


__all__ = [
    "GlobalSearchLogsUnavailable",
    "InvalidExecutionFilter",
    "ListExecutionsPermissionDenied",
    "ListExecutionsResourcePermissionDenied",
    "SearchLogsFailed",
    "SearchLogsInvalidFilter",
    "SearchLogsInvalidScope",
    "SearchLogsInvalidTimeRange",
    "SearchLogsPermissionDenied",
    "SearchLogsQueryTooBroad",
    "SearchLogsResultTooLarge",
    "SearchLogsTimedOut",
]
