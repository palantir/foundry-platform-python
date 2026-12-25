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
from foundry_sdk.v2.filesystem import models as filesystem_models


class AndExecutionFilter(core.ModelBase):
    """Combines multiple filters with AND logic. All filters must match."""

    filters: typing.List[ExecutionFilter]
    type: typing.Literal["and"] = "and"


class AndLogFilter(core.ModelBase):
    """Combines a non-empty list of clauses with AND logic. All clauses must match."""

    filters: typing.List[LogFilterClause]
    type: typing.Literal["and"] = "and"


class DefaultExecutionBranch(core.ModelBase):
    """The execution ran on the default branch."""

    type: typing.Literal["default"] = "default"


class EqExecutionFilter(core.ModelBase):
    """Matches executions where the specified field equals the value exactly."""

    field: ExecutionField
    value: typing.Any
    """The value to match against. Type depends on the field — see `ExecutionField` docs."""

    type: typing.Literal["eq"] = "eq"


class Execution(core.ModelBase):
    """
    A single run of a Foundry compute resource (e.g., one function invocation,
    one automation run).
    """

    trace_owning_rid: filesystem_models.ResourceRid = pydantic.Field(alias=str("traceOwningRid"))  # type: ignore[literal-required]
    """
    The RID of the resource that owns the trace context for this execution. Pair with
    `foundryTraceId` to retrieve logs for the execution.
    """

    foundry_trace_id: str = pydantic.Field(alias=str("foundryTraceId"))  # type: ignore[literal-required]
    """
    The Foundry trace ID for this execution. Uniquely identifies the trace, but on its
    own is not yet sufficient to look up logs — pair with `traceOwningRid` to retrieve
    logs for the execution.
    """

    resource_rid: filesystem_models.ResourceRid = pydantic.Field(alias=str("resourceRid"))  # type: ignore[literal-required]
    """The Resource Identifier (RID) of the resource that produced this execution."""

    resource_version: str = pydantic.Field(alias=str("resourceVersion"))  # type: ignore[literal-required]
    """The version of the resource at the time of execution."""

    status: ExecutionStatus
    """Whether the execution succeeded or failed."""

    failure_reason: typing.Optional[str] = pydantic.Field(alias=str("failureReason"), default=None)  # type: ignore[literal-required]
    """
    An enumerated reason for why the execution failed, if applicable.
    This is a classification string (e.g., "invalid_parameter", "timeout"), not free-text.
    """

    start_time: core.AwareDatetime = pydantic.Field(alias=str("startTime"))  # type: ignore[literal-required]
    """The time at which the execution started."""

    duration: core_models.Duration
    """The total duration of the execution."""

    caller_rid: typing.Optional[str] = pydantic.Field(alias=str("callerRid"), default=None)  # type: ignore[literal-required]
    """
    The RID of the caller that triggered the execution (e.g., the Workshop app
    or automation that initiated it).
    """

    user_id: typing.Optional[core_models.UserId] = pydantic.Field(alias=str("userId"), default=None)  # type: ignore[literal-required]
    """The ID of the user whose action produced this execution."""

    branch: typing.Optional[ExecutionBranch] = None
    """The branch the execution ran on. Empty if the execution has no recorded branch."""


ExecutionBranch: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union["DefaultExecutionBranch", "FoundryExecutionBranch"],
    pydantic.Field(discriminator="type"),
]
"""The branch an execution ran on."""


ExecutionField: typing_extensions.TypeAlias = typing.Literal[
    "status",
    "duration",
    "userId",
    "callerRid",
    "resourceVersion",
    "failureReason",
    "foundryTraceId",
    "traceOwningRid",
    "branch",
]
"""
The Execution property being filtered. Each field supports a specific set of operators:
- `status` (enum: SUCCEEDED, FAILED): `eq`, `in`
- `duration` (Core.Duration): `gte`, `lte`
- `userId` (Core.UserId): `eq`, `in`, `isNull`
- `callerRid` (string): `eq`, `in`, `isNull`
- `resourceVersion` (string): `eq`, `in`
- `failureReason` (string): `eq`, `in`
- `foundryTraceId` (string): `eq`, `in`
- `traceOwningRid` (string): `eq`, `in`
- `branch` (string): `eq`, `in`, `isNull`. The Foundry branch, specified as either its RID or dataset
  branch identifier. Other branch names, including `main` and `master`, match the default branch.
  RIDs and dataset branch identifiers that cannot be found are rejected with `FoundryBranchNotFound`.
  `isNull` matches executions with no recorded branch. Omit this field to include executions from all
  branches.
"""


ExecutionFilter: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union[
        "NotExecutionFilter",
        "OrExecutionFilter",
        "InExecutionFilter",
        "AndExecutionFilter",
        "IsNullExecutionFilter",
        "GteExecutionFilter",
        "EqExecutionFilter",
        "LteExecutionFilter",
    ],
    pydantic.Field(discriminator="type"),
]
"""
Filter for execution search. Operators (`eq`, `gte`, `lte`, `in`, `isNull`) are the
discriminator; the `field` parameter names the Execution property to filter on;
`value` is the operand. Compose with `and`, `or`, and `not`.

Not every operator is valid for every field; invalid combinations are rejected with
`InvalidExecutionFilter`. See `ExecutionField` for the available fields.
"""


ExecutionStatus: typing_extensions.TypeAlias = typing.Literal["SUCCEEDED", "FAILED"]
"""The status of an execution."""


class FoundryExecutionBranch(core.ModelBase):
    """The execution ran on a Foundry branch other than the default branch."""

    branch: core_models.FoundryBranch
    """The RID of the branch."""

    type: typing.Literal["branch"] = "branch"


class FoundryTraceIdLogFilter(core.ModelBase):
    """FoundryTraceIdLogFilter"""

    values: typing.List[str]
    """Non-empty list of Foundry trace IDs, any of which may match."""

    type: typing.Literal["foundryTraceId"] = "foundryTraceId"


class GteExecutionFilter(core.ModelBase):
    """
    Matches executions where the specified field is greater than or equal to the value.
    Only valid for ordered fields (currently `duration`).
    """

    field: ExecutionField
    value: core_models.Duration
    """
    The lower bound (inclusive). Supported units: MILLISECONDS, SECONDS, MINUTES, HOURS.
    Negative values are rejected.
    """

    type: typing.Literal["gte"] = "gte"


class InExecutionFilter(core.ModelBase):
    """Matches executions where the specified field is one of the values in the list."""

    field: ExecutionField
    value: typing.List[typing.Any]
    """List of values to match against. Element type depends on the field."""

    type: typing.Literal["in"] = "in"


class IsNullExecutionFilter(core.ModelBase):
    """
    Matches executions where the specified field is absent. Only valid for optional fields
    (e.g., `callerRid` for "no caller", `userId` for system-triggered executions).
    """

    field: ExecutionField
    type: typing.Literal["isNull"] = "isNull"


class LevelLogFilter(core.ModelBase):
    """LevelLogFilter"""

    values: typing.List[LogLevel]
    """Non-empty list of log levels, any of which may match."""

    type: typing.Literal["level"] = "level"


class ListExecutionsResourceRequest(core.ModelBase):
    """ListExecutionsResourceRequest"""

    start_time: typing.Optional[core.AwareDatetime] = pydantic.Field(alias=str("startTime"), default=None)  # type: ignore[literal-required]
    """Return executions that started at or after this time. Defaults to 24 hours ago."""

    end_time: typing.Optional[core.AwareDatetime] = pydantic.Field(alias=str("endTime"), default=None)  # type: ignore[literal-required]
    """Return executions that started before this time (exclusive). Defaults to now."""

    where: typing.Optional[ExecutionFilter] = None
    """Optional filter to narrow the execution results."""

    page_size: typing.Optional[core_models.PageSize] = pydantic.Field(alias=str("pageSize"), default=None)  # type: ignore[literal-required]
    """The maximum number of executions to return per page. Maximum value is 100."""

    page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("pageToken"), default=None)  # type: ignore[literal-required]
    """A token to retrieve the next page of results from a previous request."""


class ListExecutionsResponse(core.ModelBase):
    """A page of execution results."""

    data: typing.List[Execution]
    """The list of executions matching the query."""

    next_page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("nextPageToken"), default=None)  # type: ignore[literal-required]


class Log(core.ModelBase):
    """Log"""

    log_id: LogId = pydantic.Field(alias=str("logId"))  # type: ignore[literal-required]
    """The stable identifier of this log entry."""

    span_id: LogSpanId = pydantic.Field(alias=str("spanId"))  # type: ignore[literal-required]
    """The OpenTelemetry-compliant span ID associated with this log entry."""

    resource_rid: filesystem_models.ResourceRid = pydantic.Field(alias=str("resourceRid"))  # type: ignore[literal-required]
    """The RID of the resource that emitted this log."""

    level: LogLevel
    """The severity level of the log entry."""

    time: LogTime
    """The time at which the log was emitted."""

    message: LogMessage
    """The log message."""

    foundry_trace_id: LogFoundryTraceId = pydantic.Field(alias=str("foundryTraceId"))  # type: ignore[literal-required]
    """The Foundry trace ID associated with this log entry."""

    trace_owning_rid: filesystem_models.ResourceRid = pydantic.Field(alias=str("traceOwningRid"))  # type: ignore[literal-required]
    """The RID of the resource that owns the trace context for this log entry."""

    content: typing.Optional[typing.Any] = None
    """The raw log payload, which may be plain text or structured JSON."""

    resource_version: LogResourceVersion = pydantic.Field(alias=str("resourceVersion"))  # type: ignore[literal-required]
    """The version of the producing resource when the log was emitted."""

    user_id: typing.Optional[core_models.UserId] = pydantic.Field(alias=str("userId"), default=None)  # type: ignore[literal-required]
    """The ID of the user whose action produced this log entry."""

    origin_type: typing.Optional[OriginType] = pydantic.Field(alias=str("originType"), default=None)  # type: ignore[literal-required]
    """Type of origin that emitted this log line."""

    tags: typing.Dict[str, str]
    """Service-defined tags attached to this log entry."""

    service_name: LogServiceName = pydantic.Field(alias=str("serviceName"))  # type: ignore[literal-required]
    """The name of the service that emitted the log."""

    resource_branch_rid: typing.Optional[filesystem_models.ResourceRid] = pydantic.Field(alias=str("resourceBranchRid"), default=None)  # type: ignore[literal-required]
    """The global branch RID of the resource that emitted the log."""

    scenario_rid: typing.Optional[filesystem_models.ResourceRid] = pydantic.Field(alias=str("scenarioRid"), default=None)  # type: ignore[literal-required]
    """The scenario associated with the execution that emitted the log."""

    parameters: typing.Dict[str, typing.Any]
    """Service-defined parameters attached to this log entry."""

    log_group_id: typing.Optional[str] = pydantic.Field(alias=str("logGroupId"), default=None)  # type: ignore[literal-required]
    """A stable activity identifier shared by related logs when available."""


LogFilter: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union[
        "SpanIdLogFilter",
        "OriginTypeLogFilter",
        "NotLogFilter",
        "FoundryTraceIdLogFilter",
        "LogLineContainsLogFilter",
        "LevelLogFilter",
        "AndLogFilter",
        "TraceOwningRidLogFilter",
        "ResourceRidLogFilter",
    ],
    pydantic.Field(discriminator="type"),
]
"""A log-search filter. Supports a single field filter, negation, or a flat conjunction."""


LogFilterClause: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union[
        "SpanIdLogFilter",
        "OriginTypeLogFilter",
        "NotLogFilter",
        "FoundryTraceIdLogFilter",
        "LogLineContainsLogFilter",
        "LevelLogFilter",
        "TraceOwningRidLogFilter",
        "ResourceRidLogFilter",
    ],
    pydantic.Field(discriminator="type"),
]
"""A field filter or negation within a conjunction."""


LogFoundryTraceId: typing_extensions.TypeAlias = str
"""The Foundry trace ID associated with this log entry."""


LogId: typing_extensions.TypeAlias = core.UUID
"""The stable identifier of a log entry."""


LogLevel: typing_extensions.TypeAlias = typing.Literal[
    "FATAL", "ERROR", "WARN", "INFO", "DEBUG", "TRACE"
]
"""The severity level of a log entry."""


class LogLineContainsLogFilter(core.ModelBase):
    """
    Matches the serialized log line against one or more non-empty snippets. `*` is a glob
    wildcard matching zero or more characters; there is no literal-asterisk escape. A log
    matches when its serialized line contains any of the provided snippets.
    """

    values: typing.List[str]
    """Non-empty list of snippets, any of which may match."""

    type: typing.Literal["logLineContains"] = "logLineContains"


LogMessage: typing_extensions.TypeAlias = str
"""The log message."""


LogResourceVersion: typing_extensions.TypeAlias = str
"""The version of the producing resource when the log was emitted."""


LogSearchScope: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union["ProjectLogSearchScope", "ResourceLogSearchScope"],
    pydantic.Field(discriminator="type"),
]
"""The non-empty set of resources or projects whose logs should be searched."""


LogServiceName: typing_extensions.TypeAlias = str
"""The name of the service that emitted the log."""


LogSortOrder: typing_extensions.TypeAlias = typing.Literal["TIME_ASC", "TIME_DESC"]
"""The order in which matching logs are returned."""


LogSpanId: typing_extensions.TypeAlias = str
"""The OpenTelemetry-compliant span ID associated with this log entry."""


LogTime: typing_extensions.TypeAlias = core.AwareDatetime
"""The time at which the log was emitted."""


class LteExecutionFilter(core.ModelBase):
    """
    Matches executions where the specified field is less than or equal to the value.
    Only valid for ordered fields (currently `duration`).
    """

    field: ExecutionField
    value: core_models.Duration
    """
    The upper bound (inclusive). Supported units: MILLISECONDS, SECONDS, MINUTES, HOURS.
    Negative values are rejected.
    """

    type: typing.Literal["lte"] = "lte"


NegatableLogFilter: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union[
        "OriginTypeLogFilter",
        "FoundryTraceIdLogFilter",
        "LogLineContainsLogFilter",
        "LevelLogFilter",
        "TraceOwningRidLogFilter",
        "ResourceRidLogFilter",
    ],
    pydantic.Field(discriminator="type"),
]
"""A field filter that supports negation."""


class NotExecutionFilter(core.ModelBase):
    """Negates a filter."""

    filter: ExecutionFilter
    type: typing.Literal["not"] = "not"


class NotLogFilter(core.ModelBase):
    """Negates a field filter."""

    filter: NegatableLogFilter
    type: typing.Literal["not"] = "not"


class OrExecutionFilter(core.ModelBase):
    """Combines multiple filters with OR logic. At least one filter must match."""

    filters: typing.List[ExecutionFilter]
    type: typing.Literal["or"] = "or"


OriginType: typing_extensions.TypeAlias = typing.Literal["USER", "FOUNDRY"]
"""Indicates whether a log entry was emitted by user code or Foundry platform code."""


class OriginTypeLogFilter(core.ModelBase):
    """OriginTypeLogFilter"""

    values: typing.List[OriginType]
    """Non-empty list of origin types, any of which may match."""

    type: typing.Literal["originType"] = "originType"


class ProjectLogSearchScope(core.ModelBase):
    """ProjectLogSearchScope"""

    project_rids: typing.List[filesystem_models.ProjectRid] = pydantic.Field(alias=str("projectRids"))  # type: ignore[literal-required]
    """Projects whose resources should be included in the search scope. Must not be empty."""

    strategy: typing.Optional[ResourceScopeStrategy] = None
    """Defaults to `ANY_RELATED`."""

    type: typing.Literal["projects"] = "projects"


class ResourceLogSearchScope(core.ModelBase):
    """ResourceLogSearchScope"""

    resource_rids: typing.List[filesystem_models.ResourceRid] = pydantic.Field(alias=str("resourceRids"))  # type: ignore[literal-required]
    """Resources to include in the search scope. Must not be empty."""

    strategy: typing.Optional[ResourceScopeStrategy] = None
    """Defaults to `ANY_RELATED`."""

    type: typing.Literal["resources"] = "resources"


class ResourceRidLogFilter(core.ModelBase):
    """
    Narrows results within the search scope to logs produced by any of these resources. This
    does not expand the search scope; every matching log must also satisfy the selected scope.
    """

    values: typing.List[filesystem_models.ResourceRid]
    """Non-empty list of resource RIDs, any of which may match."""

    type: typing.Literal["resourceRid"] = "resourceRid"


ResourceScopeStrategy: typing_extensions.TypeAlias = typing.Literal["ANY_RELATED", "CALL_CHAIN"]
"""
Determines how multiple selected resources are matched. `ANY_RELATED` returns a log when
any selected resource either produced the log or owns its trace. `CALL_CHAIN` returns a log
when its producing resource and trace-owning resource are both selected, showing activity
that connects the selected resources. When only trace-owning resources are selected,
`CALL_CHAIN` also includes logs produced by their downstream resources.

Both strategies behave the same when only one resource is selected.
"""


class SearchLogsRequest(core.ModelBase):
    """SearchLogsRequest"""

    scope: LogSearchScope
    """Non-empty resource or project scope to search."""

    start_time: typing.Optional[core.AwareDatetime] = pydantic.Field(alias=str("startTime"), default=None)  # type: ignore[literal-required]
    """
    Return log entries emitted at or after this time. Defaults to 24 hours before
    `endTime`.
    """

    end_time: typing.Optional[core.AwareDatetime] = pydantic.Field(alias=str("endTime"), default=None)  # type: ignore[literal-required]
    """Return log entries emitted before this time (exclusive). Defaults to now."""

    where: typing.Optional[LogFilter] = None
    """Optional filter to narrow results. Use `and` to require multiple clauses."""

    sort_order: typing.Optional[LogSortOrder] = pydantic.Field(alias=str("sortOrder"), default=None)  # type: ignore[literal-required]
    """Sort order for matching logs. Defaults to `TIME_DESC`."""

    page_size: typing.Optional[core_models.PageSize] = pydantic.Field(alias=str("pageSize"), default=None)  # type: ignore[literal-required]
    """
    The maximum number of log entries to return per page. Defaults to 25 and cannot
    exceed 25.
    """

    page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("pageToken"), default=None)  # type: ignore[literal-required]
    """A token to retrieve the next page of results from a previous request."""


class SearchLogsResponse(core.ModelBase):
    """A page of log search results."""

    data: typing.List[Log]
    """The log entries matching the query in the requested order."""

    next_page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("nextPageToken"), default=None)  # type: ignore[literal-required]
    result_truncated: bool = pydantic.Field(alias=str("resultTruncated"))  # type: ignore[literal-required]
    """Whether additional matching logs were omitted because the search reached its result limit."""


class SpanIdLogFilter(core.ModelBase):
    """Matches logs from up to 100 spans within one Foundry trace."""

    foundry_trace_id: str = pydantic.Field(alias=str("foundryTraceId"))  # type: ignore[literal-required]
    span_ids: typing.List[str] = pydantic.Field(alias=str("spanIds"))  # type: ignore[literal-required]
    """Non-empty list of 16-character lowercase hexadecimal span IDs."""

    type: typing.Literal["spanId"] = "spanId"


class TraceOwningRidLogFilter(core.ModelBase):
    """TraceOwningRidLogFilter"""

    values: typing.List[filesystem_models.ResourceRid]
    """Non-empty list of trace-owning resource RIDs, any of which may match."""

    type: typing.Literal["traceOwningRid"] = "traceOwningRid"


core.resolve_forward_references_in_module(__name__)

__all__ = [
    "AndExecutionFilter",
    "AndLogFilter",
    "DefaultExecutionBranch",
    "EqExecutionFilter",
    "Execution",
    "ExecutionBranch",
    "ExecutionField",
    "ExecutionFilter",
    "ExecutionStatus",
    "FoundryExecutionBranch",
    "FoundryTraceIdLogFilter",
    "GteExecutionFilter",
    "InExecutionFilter",
    "IsNullExecutionFilter",
    "LevelLogFilter",
    "ListExecutionsResourceRequest",
    "ListExecutionsResponse",
    "Log",
    "LogFilter",
    "LogFilterClause",
    "LogFoundryTraceId",
    "LogId",
    "LogLevel",
    "LogLineContainsLogFilter",
    "LogMessage",
    "LogResourceVersion",
    "LogSearchScope",
    "LogServiceName",
    "LogSortOrder",
    "LogSpanId",
    "LogTime",
    "LteExecutionFilter",
    "NegatableLogFilter",
    "NotExecutionFilter",
    "NotLogFilter",
    "OrExecutionFilter",
    "OriginType",
    "OriginTypeLogFilter",
    "ProjectLogSearchScope",
    "ResourceLogSearchScope",
    "ResourceRidLogFilter",
    "ResourceScopeStrategy",
    "SearchLogsRequest",
    "SearchLogsResponse",
    "SpanIdLogFilter",
    "TraceOwningRidLogFilter",
]
