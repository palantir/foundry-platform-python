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
from foundry_sdk.v2.ontologies import models as ontologies_models

AgentApiName: typing_extensions.TypeAlias = str
"""The name of the Agent in the API."""


class AgentApiNameIdentifier(core.ModelBase):
    """Identifies an Agent by its API name within an ontology."""

    ontology: ontologies_models.OntologyIdentifier
    agent_api_name: AgentApiName = pydantic.Field(alias=str("agentApiName"))  # type: ignore[literal-required]
    type: typing.Literal["agentApiName"] = "agentApiName"


class AgentDefinitionVersion(core.ModelBase):
    """AgentDefinitionVersion"""

    version: AgentVersion
    agent_rid: AgentRid = pydantic.Field(alias=str("agentRid"))  # type: ignore[literal-required]
    created_time: core_models.CreatedTime = pydantic.Field(alias=str("createdTime"))  # type: ignore[literal-required]
    created_by: core_models.CreatedBy = pydantic.Field(alias=str("createdBy"))  # type: ignore[literal-required]
    argument_definitions: typing.List[ArgumentDefinition] = pydantic.Field(alias=str("argumentDefinitions"))  # type: ignore[literal-required]
    event_definitions: typing.List[EventDefinition] = pydantic.Field(alias=str("eventDefinitions"))  # type: ignore[literal-required]
    agent_state_type: DataType = pydantic.Field(alias=str("agentStateType"))  # type: ignore[literal-required]
    context_item_definitions: typing.List[ContextItemDefinition] = pydantic.Field(alias=str("contextItemDefinitions"))  # type: ignore[literal-required]


AgentRid: typing_extensions.TypeAlias = core.RID
"""The unique resource identifier of an Agent. Can be used to interact with other Foundry APIs."""


class AgentSession(core.ModelBase):
    """AgentSession"""

    id: SessionId
    agent_rid: AgentRid = pydantic.Field(alias=str("agentRid"))  # type: ignore[literal-required]
    """The Agent the session was created for."""

    agent_api_name_identifier: typing.Optional[AgentApiNameIdentifier] = pydantic.Field(alias=str("agentApiNameIdentifier"), default=None)  # type: ignore[literal-required]
    """
    The Agent API name and ontology RID for the Agent the session was created for.
    Empty if the Agent does not have an ontology binding.
    """

    agent_version: AgentVersion = pydantic.Field(alias=str("agentVersion"))  # type: ignore[literal-required]
    """The Agent version the session was created for."""

    metadata: SessionMetadata
    """Additional metadata for the Agent session."""


class AgentState(core.ModelBase):
    """Additional state persisted in the session. Specific to the Agent implementation."""

    data: JsonValue


AgentVersion: typing_extensions.TypeAlias = str
"""
Identifies a version of an Agent. Written `<major>.<minor>.<patch>-<tag>`, where `-<tag>` is optional.
Examples: `1.2.3`, `1.2.3-rc1`.
"""


class ArgumentDefinition(core.ModelBase):
    """The definition of a single argument."""

    name: ArgumentName
    data_type: DataType = pydantic.Field(alias=str("dataType"))  # type: ignore[literal-required]
    is_optional: typing.Optional[bool] = pydantic.Field(alias=str("isOptional"), default=None)  # type: ignore[literal-required]
    """
    Deprecated. Use `requirement` instead.
    Whether the argument is optional. If false or absent, the argument is required unless a default value is declared.
    """

    requirement: ArgumentRequirement
    """Whether the caller must provide this argument when starting an agent session."""


ArgumentName: typing_extensions.TypeAlias = str
"""The name of an input accepted when creating an Agent session."""


ArgumentRequirement: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union["OptionalArgument", "RequiredArgument"], pydantic.Field(discriminator="type")
]
"""ArgumentRequirement"""


ConsistencyKey: typing_extensions.TypeAlias = str
"""
An opaque value identifying observed Agent session state. Pass a key returned for a session to a later state
request for the same session to require state at least that recent.
"""


class ContextItem(core.ModelBase):
    """A unit of context data in the session, such as a user message or tool call."""

    context_item_type: ContextItemType = pydantic.Field(alias=str("contextItemType"))  # type: ignore[literal-required]
    data: JsonValue
    """The context item data, structured according to the Agent implementation."""


class ContextItemDefinition(core.ModelBase):
    """
    The definition of a single type of context item that the Agent supports. Context items are a strongly typed unit of context
    data in a session, and can be used to build rich UIs for sessions. Context items definitions are declared when the Agent is published.
    """

    context_item_type: ContextItemType = pydantic.Field(alias=str("contextItemType"))  # type: ignore[literal-required]
    data_type: DataType = pydantic.Field(alias=str("dataType"))  # type: ignore[literal-required]


ContextItemId: typing_extensions.TypeAlias = core.UUID
"""Identifies a context item within an Agent session."""


ContextItemType: typing_extensions.TypeAlias = str
"""Discriminator value which identifies the context item kind."""


class CreateAgentSessionRequest(core.ModelBase):
    """CreateAgentSessionRequest"""

    agent: AgentIdentifier
    arguments: typing.Dict[ArgumentName, typing.Optional[JsonValue]]
    """
    Values for the creation arguments.

    A missing key is treated as as `undefined`. A present key with an empty value is treated as `null`.
    """

    scenario_rid: typing.Optional[ScenarioRid] = pydantic.Field(alias=str("scenarioRid"), default=None)  # type: ignore[literal-required]
    """
    The resource identifier of an ontology scenario to execute the Agent session in.
    If omitted, no explicit scenario is used.
    """

    agent_version: AgentVersion = pydantic.Field(alias=str("agentVersion"))  # type: ignore[literal-required]
    """The Agent version the session was created for."""


DataType: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union[
        core_models.DateType,
        "StructType",
        core_models.StringType,
        "NullableType",
        core_models.DoubleType,
        core_models.IntegerType,
        core_models.FloatType,
        "ListType",
        "DiscriminatedUnionType",
        core_models.LongType,
        core_models.BooleanType,
        "ObjectSetType",
        "RecordType",
        core_models.ShortType,
        core_models.TimestampType,
        "ObjectReferenceType",
    ],
    pydantic.Field(discriminator="type"),
]
"""
Describes the supported schema for a piece of data, for example an event payload or the data for a context
item.

Values of the following types are represented directly in JSON:

| Type | JSON representation | Example |
| --- | --- | --- |
| `boolean` | A JSON boolean. | `true` |
| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |
| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |
| `float` | A finite 32-bit floating-point JSON number. | `1.5` |
| `double` | A finite 64-bit floating-point JSON number. | `3.14` |
| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |
| `string` | A JSON string. | `"hello"` |
| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `"2026-01-15"` |
| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `"2026-01-15T12:30:00Z"` |

For other types, see the documentation on the types themselves.
"""


class DiscriminatedUnionMember(core.ModelBase):
    """The definition of a single member of a discriminated union."""

    discriminator_value: str = pydantic.Field(alias=str("discriminatorValue"))  # type: ignore[literal-required]
    fields: typing.List[StructField]


class DiscriminatedUnionType(core.ModelBase):
    """
    An object where the value is one of multiple known types. A value of this type is represented by a JSON object
    where one property is named after the `discriminatorKey` field and the remaining properties satisfy the
    constraints of the `fields` of the corresponding member. For example `{"type": "customer", "customerId": 123}`
    or `{"type": "employee", "employeeId": "1ff8ceda-7354-4aea-8412-a7434164aca9"}`.
    """

    discriminator_key: str = pydantic.Field(alias=str("discriminatorKey"))  # type: ignore[literal-required]
    members: typing.List[DiscriminatedUnionMember]
    type: typing.Literal["discriminatedUnion"] = "discriminatedUnion"


class Event(core.ModelBase):
    """An event sent to an Agent session."""

    id: EventId
    event_type: EventType = pydantic.Field(alias=str("eventType"))  # type: ignore[literal-required]
    """Discriminator value that the Agent uses to select an event handler."""

    payload: typing.Optional[JsonValue] = None
    """
    The expected shape of this value is defined in eventDefinitions on the AgentDefinitionVersion.
    An empty value is treated as `null`.
    """


class EventDefinition(core.ModelBase):
    """
    The definition of a single type of event that can be sent to an Agent. Events are used to interact with agent sessions after
    they have been created. Event definitions are declared when the Agent is published.
    """

    event_type: EventType = pydantic.Field(alias=str("eventType"))  # type: ignore[literal-required]
    payload_type: DataType = pydantic.Field(alias=str("payloadType"))  # type: ignore[literal-required]


EventId: typing_extensions.TypeAlias = core.UUID
"""
A caller-generated key for the event. Within a session, only the first event submitted with a given identifier
is handled. Reuse an identifier only when retrying the same event.
"""


EventType: typing_extensions.TypeAlias = str
"""Discriminator value which identifies the event kind."""


class FullSessionMetadata(core.ModelBase):
    """The full, unredacted metadata for an Agent session."""

    scenario_rid: typing.Optional[ScenarioRid] = pydantic.Field(alias=str("scenarioRid"), default=None)  # type: ignore[literal-required]
    """
    The resource identifier of the ontology scenario the Agent session executes in.
    Empty if no explicit scenario is used.
    """

    type: typing.Literal["full"] = "full"


GetStateResponse: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union["SessionStateBehind", "SessionStateAvailable", "SessionNotReady"],
    pydantic.Field(discriminator="type"),
]
"""The result of reading Agent session state."""


JsonValue: typing_extensions.TypeAlias = typing.Any
"""
A JSON value whose expected shape is defined by the Agent implementation. Values are provided as direct JSON,
for example `{"name": "Alice"}`, rather than as a JSON-encoded string such as `"{\\"name\\": \\"Alice\\"}"`.
"""


class ListType(core.ModelBase):
    """
    A list of elements where each element has the same type. A value of this type is represented by a JSON array,
    for example `[1, 2, 3]`.
    """

    element_type: DataType = pydantic.Field(alias=str("elementType"))  # type: ignore[literal-required]
    type: typing.Literal["list"] = "list"


class NullableType(core.ModelBase):
    """A value of this type is either JSON `null` or a value represented according to `wrappedType`."""

    wrapped_type: DataType = pydantic.Field(alias=str("wrappedType"))  # type: ignore[literal-required]
    type: typing.Literal["nullable"] = "nullable"


class ObjectReferenceType(core.ModelBase):
    """
    A reference to an object of a specific object type in the Ontology. A value of this type is represented by a
    JSON object of the format `{"ontologyRid": "ri.ontology.main.ontology.def0ca71-bafa-4a0b-9575-5174961ac9d2", "objectTypeApiName": "Customer", "primaryKey": {"customerId": 123}}`,
    where `primaryKey` is an object where the keys are `propertyApiName` and the values are values of the given
    property type.
    """

    ontology_api_name: ontologies_models.OntologyApiName = pydantic.Field(alias=str("ontologyApiName"))  # type: ignore[literal-required]
    object_type_api_name: ontologies_models.ObjectTypeApiName = pydantic.Field(alias=str("objectTypeApiName"))  # type: ignore[literal-required]
    type: typing.Literal["object"] = "object"


class ObjectSetType(core.ModelBase):
    """
    A reference to an object set containing objects of a specific object type. A value of this type is represented
    by a JSON string containing an object set RID, for example `"ri.object-set.main.object-set.082ecf59-4302-4a75-9283-810166df1900"`.
    """

    ontology_api_name: ontologies_models.OntologyApiName = pydantic.Field(alias=str("ontologyApiName"))  # type: ignore[literal-required]
    object_type_api_name: ontologies_models.ObjectTypeApiName = pydantic.Field(alias=str("objectTypeApiName"))  # type: ignore[literal-required]
    type: typing.Literal["objectSet"] = "objectSet"


class OptionalArgument(core.ModelBase):
    """The argument can be omitted when starting an agent session."""

    default_value: typing.Optional[JsonValue] = pydantic.Field(alias=str("defaultValue"), default=None)  # type: ignore[literal-required]
    """The default value used by the agent runtime if this argument is omitted when starting an agent session."""

    type: typing.Literal["optional"] = "optional"


class RecordType(core.ModelBase):
    """
    An object that supports arbitrary string keys. The values all need to have the same type. A value of this type
    is represented by a JSON object, for example `{"first": 1, "second": 2}`.
    """

    value_type: DataType = pydantic.Field(alias=str("valueType"))  # type: ignore[literal-required]
    type: typing.Literal["record"] = "record"


class RedactedSessionMetadata(core.ModelBase):
    """
    A redacted view of the metadata for an Agent session. Returned when the caller does not have permission to view
    the full metadata for the session.
    """

    type: typing.Literal["redacted"] = "redacted"


class RequiredArgument(core.ModelBase):
    """The caller must provide this argument when starting an agent session."""

    type: typing.Literal["required"] = "required"


ScenarioRid: typing_extensions.TypeAlias = core.RID
"""The unique resource identifier of an ontology scenario."""


class SendEventAccepted(core.ModelBase):
    """The event was accepted for asynchronous handling."""

    consistency_key: ConsistencyKey = pydantic.Field(alias=str("consistencyKey"))  # type: ignore[literal-required]
    """
    The consistency key for the accepted event. Can be passed to the `getSessionState` endpoint to ensure that
    the returned state includes the result of handling the event.
    """

    type: typing.Literal["accepted"] = "accepted"


class SendEventRequest(core.ModelBase):
    """SendEventRequest"""

    event: Event


class SendEventResponse(core.ModelBase):
    """The response to sending an event."""

    result: SendEventResult


SendEventResult: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union["SendEventAccepted", "SendEventSessionNotReady"],
    pydantic.Field(discriminator="type"),
]
"""
The result of sending an event. Indicates whether the event was accepted for asynchronous handling. A
`sessionNotReady` status means the session has not started and cannot accept events yet. Retry after a short
delay.
"""


class SendEventSessionNotReady(core.ModelBase):
    """The session has not started and cannot accept events yet. Retry after a short delay."""

    type: typing.Literal["sessionNotReady"] = "sessionNotReady"


SessionId: typing_extensions.TypeAlias = str
"""Identifies an Agent session."""


SessionMetadata: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union["RedactedSessionMetadata", "FullSessionMetadata"],
    pydantic.Field(discriminator="type"),
]
"""Additional metadata for an Agent session."""


class SessionNotReady(core.ModelBase):
    """The session has not started and its state cannot be read yet. Retry after a short delay."""

    type: typing.Literal["notReady"] = "notReady"


class SessionStateAvailable(core.ModelBase):
    """The requested state and its session status are available."""

    arguments: typing.Dict[ArgumentName, typing.Optional[JsonValue]]
    """
    The original session arguments, structured according to the selected Agent version.

    A present key with an empty value is treated as `null`.
    """

    consistency_key: ConsistencyKey = pydantic.Field(alias=str("consistencyKey"))  # type: ignore[literal-required]
    """Identifies the latest session state reflected by this response."""

    agent_state: AgentState = pydantic.Field(alias=str("agentState"))  # type: ignore[literal-required]
    context_items: typing.Dict[ContextItemId, ContextItem] = pydantic.Field(alias=str("contextItems"))  # type: ignore[literal-required]
    """Every context item known to the session, keyed by its identifier."""

    context_item_order: typing.List[ContextItemId] = pydantic.Field(alias=str("contextItemOrder"))  # type: ignore[literal-required]
    """The top-level order of context items."""

    status: SessionStatus
    type: typing.Literal["available"] = "available"


class SessionStateBehind(core.ModelBase):
    """
    The server has not yet observed the requested consistency key. The session may or may not have started. Retry
    the request after a short delay.
    """

    type: typing.Literal["behind"] = "behind"


SessionStatus: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union[
        "SessionStatusCanceled",
        "SessionStatusCompleted",
        "SessionStatusFailed",
        "SessionStatusLive",
    ],
    pydantic.Field(discriminator="type"),
]
"""The current lifecycle status of an Agent session."""


class SessionStatusCanceled(core.ModelBase):
    """The session has been canceled. It is not doing any work and cannot accept new events."""

    type: typing.Literal["canceled"] = "canceled"


class SessionStatusCompleted(core.ModelBase):
    """The session has completed. It is not doing any work and cannot accept new events."""

    type: typing.Literal["completed"] = "completed"


class SessionStatusFailed(core.ModelBase):
    """The session has failed. It is not doing any work and cannot accept new events."""

    type: typing.Literal["failed"] = "failed"


class SessionStatusLive(core.ModelBase):
    """
    The session is live and can do more work. This does not mean the Agent is currently working; the Agent may be
    suspended and waiting to be triggered by an event.
    """

    type: typing.Literal["live"] = "live"


class StructField(core.ModelBase):
    """A single field for a `StructType`."""

    name: str
    data_type: DataType = pydantic.Field(alias=str("dataType"))  # type: ignore[literal-required]
    is_optional: typing.Optional[bool] = pydantic.Field(alias=str("isOptional"), default=None)  # type: ignore[literal-required]
    """If the field is optional. If absent, the field is required."""


class StructType(core.ModelBase):
    """
    An object with fixed keys, where values can be of mixed types. A value of this type is represented by a JSON
    object, for example `{"entityType": "customer", "id": 123}`.
    """

    fields: typing.List[StructField]
    type: typing.Literal["struct"] = "struct"


AgentIdentifier: typing_extensions.TypeAlias = AgentApiNameIdentifier
"""Identifies an Agent."""


core.resolve_forward_references_in_module(__name__)

__all__ = [
    "AgentApiName",
    "AgentApiNameIdentifier",
    "AgentDefinitionVersion",
    "AgentIdentifier",
    "AgentRid",
    "AgentSession",
    "AgentState",
    "AgentVersion",
    "ArgumentDefinition",
    "ArgumentName",
    "ArgumentRequirement",
    "ConsistencyKey",
    "ContextItem",
    "ContextItemDefinition",
    "ContextItemId",
    "ContextItemType",
    "CreateAgentSessionRequest",
    "DataType",
    "DiscriminatedUnionMember",
    "DiscriminatedUnionType",
    "Event",
    "EventDefinition",
    "EventId",
    "EventType",
    "FullSessionMetadata",
    "GetStateResponse",
    "JsonValue",
    "ListType",
    "NullableType",
    "ObjectReferenceType",
    "ObjectSetType",
    "OptionalArgument",
    "RecordType",
    "RedactedSessionMetadata",
    "RequiredArgument",
    "ScenarioRid",
    "SendEventAccepted",
    "SendEventRequest",
    "SendEventResponse",
    "SendEventResult",
    "SendEventSessionNotReady",
    "SessionId",
    "SessionMetadata",
    "SessionNotReady",
    "SessionStateAvailable",
    "SessionStateBehind",
    "SessionStatus",
    "SessionStatusCanceled",
    "SessionStatusCompleted",
    "SessionStatusFailed",
    "SessionStatusLive",
    "StructField",
    "StructType",
]
