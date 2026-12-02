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
    """Combines multiple filters with AND logic. All filters must match."""

    filters: typing.List[LogFilter]
    type: typing.Literal["and"] = "and"


class EqExecutionFilter(core.ModelBase):
    """Matches executions where the specified field equals the value exactly."""

    field: ExecutionField
    value: typing.Any
    """The value to match against. Type depends on the field — see `ExecutionField` docs."""

    type: typing.Literal["eq"] = "eq"


class EqLogFilter(core.ModelBase):
    """Matches log entries where the specified field equals the value exactly."""

    field: LogField
    value: typing.Any
    """The value to match against. Type depends on the field — see `LogField` docs."""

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


ExecutionField: typing_extensions.TypeAlias = typing.Literal[
    "status",
    "duration",
    "userId",
    "callerRid",
    "resourceVersion",
    "failureReason",
    "foundryTraceId",
    "traceOwningRid",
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


class InLogFilter(core.ModelBase):
    """Matches log entries where the specified field is one of the values in the list."""

    field: LogField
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


class IsNullLogFilter(core.ModelBase):
    """
    Matches log entries where the specified field is absent. Only valid for optional fields
    (currently `originType`).
    """

    field: LogField
    type: typing.Literal["isNull"] = "isNull"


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

    span_id: LogSpanId = pydantic.Field(alias=str("spanId"))  # type: ignore[literal-required]
    """The OpenTelemetry-compliant span ID uniquely identifying this log entry within its trace."""

    resource_rid: filesystem_models.ResourceRid = pydantic.Field(alias=str("resourceRid"))  # type: ignore[literal-required]
    """The Resource Identifier (RID) of the resource that emitted this log."""

    level: LogLevel
    """The severity level of the log entry."""

    time: LogTime
    """The time at which the log was emitted."""

    message: LogMessage
    """The log message."""

    foundry_trace_id: LogFoundryTraceId = pydantic.Field(alias=str("foundryTraceId"))  # type: ignore[literal-required]
    """
    The Foundry trace ID associated with this log entry. Correlates with
    `Execution.foundryTraceId` for the same trace.
    """

    trace_owning_rid: filesystem_models.ResourceRid = pydantic.Field(alias=str("traceOwningRid"))  # type: ignore[literal-required]
    """The RID of the resource that owns the trace context for this log entry."""

    content: typing.Optional[str] = None
    """
    The raw log payload, which may be a plain string or a structured JSON object
    containing additional attributes beyond the log message.
    """

    resource_version: LogResourceVersion = pydantic.Field(alias=str("resourceVersion"))  # type: ignore[literal-required]
    """
    The version of the resource at the time the log was emitted.
    The format is determined by the resource type.
    """

    user_id: typing.Optional[core_models.UserId] = pydantic.Field(alias=str("userId"), default=None)  # type: ignore[literal-required]
    """The ID of the user whose action produced this log entry."""

    origin_type: typing.Optional[OriginType] = pydantic.Field(alias=str("originType"), default=None)  # type: ignore[literal-required]
    """Type of origin that emitted this log line."""

    tags: typing.Dict[str, str]
    """
    Service-defined tags attached to this log entry. The `x-b3-traceId` is exposed
    here when present.
    """


LogField: typing_extensions.TypeAlias = typing.Literal[
    "level", "resourceRid", "logLine", "originType"
]
"""
The Log property being filtered. Each field supports a specific set of operators:
- `level` (enum: FATAL/ERROR/WARN/INFO/DEBUG/TRACE): `eq`, `in`
- `resourceRid` (Filesystem.ResourceRid): `eq`, `in`
- `logLine` (string): `matches` — substring match against the serialized form of
  the log entry
- `originType` (enum: USER/FOUNDRY): `eq`, `in`
"""


LogFilter: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union[
        "NotLogFilter",
        "OrLogFilter",
        "InLogFilter",
        "AndLogFilter",
        "IsNullLogFilter",
        "EqLogFilter",
        "MatchesLogFilter",
    ],
    pydantic.Field(discriminator="type"),
]
"""
Filter for log search. Operators (`eq`, `matches`, `in`, `isNull`) are the
discriminator; the `field` parameter names the Log property to filter on;
`value` is the operand. Compose with `and`, `or`, and `not`.

Not every operator is valid for every field; invalid combinations are rejected with
`InvalidSearchLogsFilter`. See `LogField` for the available fields.
"""


LogFoundryTraceId: typing_extensions.TypeAlias = str
"""
The Foundry trace ID associated with this log entry. Correlates with
`Execution.foundryTraceId` for the same trace.
"""


LogLevel: typing_extensions.TypeAlias = typing.Literal[
    "FATAL", "ERROR", "WARN", "INFO", "DEBUG", "TRACE"
]
"""The severity level of a log entry."""


LogMessage: typing_extensions.TypeAlias = str
"""The log message."""


LogResourceVersion: typing_extensions.TypeAlias = str
"""
The version of the resource at the time the log was emitted.
The format is determined by the resource type.
"""


LogSpanId: typing_extensions.TypeAlias = str
"""The OpenTelemetry-compliant span ID uniquely identifying this log entry within its trace."""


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


class MatchesLogFilter(core.ModelBase):
    """
    Matches log entries where the specified field contains the given substring.
    Only valid for string-typed fields (currently `logLine`).
    """

    field: LogField
    value: str
    """
    Substring to match against, e.g. `"timeout"`. The `*` character is a glob
    wildcard matching zero or more characters at that position; for example,
    `"foo*bar"` matches any line where `"foo"` appears before `"bar"`.
    Consecutive `*` collapse. There is currently no way to match a literal `*`.
    """

    type: typing.Literal["matches"] = "matches"


class NotExecutionFilter(core.ModelBase):
    """Negates a filter."""

    filter: ExecutionFilter
    type: typing.Literal["not"] = "not"


class NotLogFilter(core.ModelBase):
    """Negates a filter."""

    filter: LogFilter
    type: typing.Literal["not"] = "not"


class OrExecutionFilter(core.ModelBase):
    """Combines multiple filters with OR logic. At least one filter must match."""

    filters: typing.List[ExecutionFilter]
    type: typing.Literal["or"] = "or"


class OrLogFilter(core.ModelBase):
    """Combines multiple filters with OR logic. At least one filter must match."""

    filters: typing.List[LogFilter]
    type: typing.Literal["or"] = "or"


OriginType: typing_extensions.TypeAlias = typing.Literal["USER", "FOUNDRY"]
"""Indicates whether a log entry was emitted by user code or Foundry platform code."""


class SearchLogsRequest(core.ModelBase):
    """SearchLogsRequest"""

    trace_owning_rid: filesystem_models.ResourceRid = pydantic.Field(alias=str("traceOwningRid"))  # type: ignore[literal-required]
    """The RID of the resource that owns the trace context to search within."""

    start_time: typing.Optional[core.AwareDatetime] = pydantic.Field(alias=str("startTime"), default=None)  # type: ignore[literal-required]
    """Return log entries emitted at or after this time. Defaults to 24 hours ago."""

    end_time: typing.Optional[core.AwareDatetime] = pydantic.Field(alias=str("endTime"), default=None)  # type: ignore[literal-required]
    """Return log entries emitted before this time (exclusive). Defaults to now."""

    where: typing.Optional[LogFilter] = None
    """
    Optional filter to narrow the log search results. Supports filtering by
    log level, resource, log line content, and boolean combinations (and/or/not).
    """

    page_size: typing.Optional[core_models.PageSize] = pydantic.Field(alias=str("pageSize"), default=None)  # type: ignore[literal-required]
    """The maximum number of log entries to return per page. Maximum value is 100."""

    page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("pageToken"), default=None)  # type: ignore[literal-required]
    """A token to retrieve the next page of results from a previous request."""


class SearchLogsResponse(core.ModelBase):
    """A page of log search results."""

    data: typing.List[Log]
    """The list of log entries matching the query, in chronological order."""

    next_page_token: typing.Optional[core_models.PageToken] = pydantic.Field(alias=str("nextPageToken"), default=None)  # type: ignore[literal-required]


core.resolve_forward_references_in_module(__name__)

__all__ = [
    "AndExecutionFilter",
    "AndLogFilter",
    "EqExecutionFilter",
    "EqLogFilter",
    "Execution",
    "ExecutionField",
    "ExecutionFilter",
    "ExecutionStatus",
    "GteExecutionFilter",
    "InExecutionFilter",
    "InLogFilter",
    "IsNullExecutionFilter",
    "IsNullLogFilter",
    "ListExecutionsResourceRequest",
    "ListExecutionsResponse",
    "Log",
    "LogField",
    "LogFilter",
    "LogFoundryTraceId",
    "LogLevel",
    "LogMessage",
    "LogResourceVersion",
    "LogSpanId",
    "LogTime",
    "LteExecutionFilter",
    "MatchesLogFilter",
    "NotExecutionFilter",
    "NotLogFilter",
    "OrExecutionFilter",
    "OrLogFilter",
    "OriginType",
    "SearchLogsRequest",
    "SearchLogsResponse",
]
