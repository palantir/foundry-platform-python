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


class ArrayConstraint(core.ModelBase):
    """ArrayConstraint"""

    minimum_size: typing.Optional[int] = pydantic.Field(alias=str("minimumSize"), default=None)  # type: ignore[literal-required]
    maximum_size: typing.Optional[int] = pydantic.Field(alias=str("maximumSize"), default=None)  # type: ignore[literal-required]
    unique_values: bool = pydantic.Field(alias=str("uniqueValues"))  # type: ignore[literal-required]
    value_constraint: typing.Optional[ValueTypeConstraint] = pydantic.Field(alias=str("valueConstraint"), default=None)  # type: ignore[literal-required]
    type: typing.Literal["array"] = "array"


class CancelExecutionResponse(core.ModelBase):
    """CancelExecutionResponse"""

    id: ExecutionId


DataValue: typing_extensions.TypeAlias = typing.Any
"""
Represents the value of data in the following format. Note that these values can be nested, for example an array of structs.
| Type                        | JSON encoding                                         | Example                                                                       |
|-----------------------------|-------------------------------------------------------|-------------------------------------------------------------------------------|
| Array                       | array                                                 | `["alpha", "bravo", "charlie"]`                                               |
| Attachment                  | string                                                | `"ri.attachments.main.attachment.2f944bae-5851-4204-8615-920c969a9f2e"`       |
| Boolean                     | boolean                                               | `true`                                                                        |
| Byte                        | number                                                | `31`                                                                          |
| Date                        | ISO 8601 extended local date string                   | `"2021-05-01"`                                                                |
| Decimal                     | string                                                | `"2.718281828"`                                                               |
| Float                       | number                                                | `3.14159265`                                                                  |
| Double                      | number                                                | `3.14159265`                                                                  |
| Geoshape                    | GeoJSON geometry, as an object or string              | `{"type": "Point", "coordinates": [102.0, 0.5]}`                              |
| Integer                     | number                                                | `238940`                                                                      |
| Long                        | string                                                | `"58319870951433"`                                                            |
| Marking                     | string                                                | `"MU"`                                                                        |
| Entry set                   | array of key/value entries                            | `[{"key": "alpha", "value": 1}]`                                             |
| Object                      | primary key                                           | `123`                                                                         |
| Interface object            | object type API name and primary key                  | `{"objectTypeApiName": "Aircraft", "primaryKeyValue": 123}`                   |
| Null                        | null                                                  | `null`                                                                        |
| Set                         | array                                                 | `["alpha", "bravo", "charlie"]`                                               |
| Short                       | number                                                | `8739`                                                                        |
| String                      | string                                                | `"Call me Ishmael"`                                                           |
| Struct                      | JSON object                                           | `{"name": "John Doe", "age": 42}`                                             |
| TwoDimensionalAggregation   | JSON object                                           | `{"groups": [{"key": "alpha", "value": 100}, {"key": "beta", "value": 101}]}` |
| ThreeDimensionalAggregation | JSON object                                           | `{"groups": [{"key": "NYC", "groups": [{"key": "Engineer", "value" : 100}]}]}`|
| Timestamp                   | ISO 8601 extended offset date-time string in UTC zone | `"2021-01-04T05:00:00Z"`                                                      |
"""


class EntrySetType(core.ModelBase):
    """A map represented as an array of key/value entries."""

    key_type: QueryDataType = pydantic.Field(alias=str("keyType"))  # type: ignore[literal-required]
    value_type: QueryDataType = pydantic.Field(alias=str("valueType"))  # type: ignore[literal-required]
    type: typing.Literal["entrySet"] = "entrySet"


class EnumConstraint(core.ModelBase):
    """EnumConstraint"""

    options: typing.List[typing.Any]
    type: typing.Literal["enum"] = "enum"


class ExecuteAsyncQueryRequest(core.ModelBase):
    """ExecuteAsyncQueryRequest"""

    ontology: typing.Optional[ontologies_models.OntologyIdentifier] = None
    """
    Optional ontology identifier (RID or API name).

    Used to resolve ontology-bound API names for this request,
    including queries, objects, and links.
    """

    parameters: typing.Dict[ParameterId, typing.Optional[DataValue]]
    version: typing.Optional[FunctionVersion] = None
    """The version of the query to execute. When used with `branch`, the specified version must exist on the branch."""

    branch: typing.Optional[core_models.FoundryBranch] = None
    """
    The Foundry branch to execute the query from. If not specified, the default branch is used.
    When provided without `version`, the latest version on this branch is used.
    When provided with `version`, the specified version must exist on the branch.
    """

    latest_version_resolution: typing.Optional[LatestVersionResolution] = pydantic.Field(alias=str("latestVersionResolution"), default=None)  # type: ignore[literal-required]
    include_prerelease: typing.Optional[IncludePrerelease] = pydantic.Field(alias=str("includePrerelease"), default=None)  # type: ignore[literal-required]


class ExecuteAsyncV2QueryRequest(core.ModelBase):
    """ExecuteAsyncV2QueryRequest"""

    query: FunctionIdentifier
    parameters: typing.Dict[ParameterId, typing.Optional[DataValue]]
    version: typing.Optional[FunctionVersion] = None
    """
    The exact semantic version to execute, for example `1.2.3` or `1.2.3-rc1`. The version must exist
    on the selected branch. If omitted, the default branch selects the highest published semantic version,
    excluding prereleases by default. A feature branch selects its highest visible version, including
    prereleases. Use `latestVersionResolution` and `includePrerelease` only when `version` is omitted.
    """

    branch: typing.Optional[core_models.FoundryBranch] = None
    """The Foundry branch to execute the function from. If omitted, the default branch is used."""

    latest_version_resolution: typing.Optional[LatestVersionResolution] = pydantic.Field(alias=str("latestVersionResolution"), default=None)  # type: ignore[literal-required]
    """
    Controls how the latest version is selected when `version` is omitted.
    `PUBLISH_TIME` is available when identifying the function by ontology and query API name on the default branch.
    """

    include_prerelease: typing.Optional[IncludePrerelease] = pydantic.Field(alias=str("includePrerelease"), default=None)  # type: ignore[literal-required]


ExecuteQueryAsyncResponse: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union["ExecutionSubmitted", "ExecutionCompleted"], pydantic.Field(discriminator="type")
]
"""Response from submitting a query for async execution."""


class ExecuteQueryRequest(core.ModelBase):
    """ExecuteQueryRequest"""

    parameters: typing.Dict[ParameterId, typing.Optional[DataValue]]
    version: typing.Optional[FunctionVersion] = None
    """The version of the query to execute. When used with `branch`, the specified version must exist on the branch."""

    branch: typing.Optional[core_models.FoundryBranch] = None
    """
    The Foundry branch to execute the query from. If not specified, the default branch is used.
    When provided without `version`, the latest version on this branch is used.
    When provided with `version`, the specified version must exist on the branch.
    """

    latest_version_resolution: typing.Optional[LatestVersionResolution] = pydantic.Field(alias=str("latestVersionResolution"), default=None)  # type: ignore[literal-required]
    include_prerelease: typing.Optional[IncludePrerelease] = pydantic.Field(alias=str("includePrerelease"), default=None)  # type: ignore[literal-required]


class ExecuteQueryResponse(core.ModelBase):
    """ExecuteQueryResponse"""

    value: DataValue


class ExecutionCompleted(core.ModelBase):
    """The query completed immediately. No polling needed."""

    value: DataValue
    type: typing.Literal["completed"] = "completed"


ExecutionId: typing_extensions.TypeAlias = str
"""An opaque identifier for an async query execution. Retain this value unchanged for polling and cancellation."""


class ExecutionSubmitted(core.ModelBase):
    """
    The query was submitted for async processing.
    Use the executionId to poll for results via getResult or to cancel via cancel.
    """

    execution_id: ExecutionId = pydantic.Field(alias=str("executionId"))  # type: ignore[literal-required]
    type: typing.Literal["submitted"] = "submitted"


FunctionIdentifier: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union["FunctionRidIdentifier", "FunctionOntologyIdentifier"],
    pydantic.Field(discriminator="type"),
]
"""Identifies a function by its ontology and query API name, or by its function RID."""


class FunctionOntologyIdentifier(core.ModelBase):
    """Identifies a function by its query API name within an ontology."""

    ontology: ontologies_models.OntologyIdentifier
    """Ontology identifier (RID or API name) used to look up the function."""

    api_name: QueryApiName = pydantic.Field(alias=str("apiName"))  # type: ignore[literal-required]
    type: typing.Literal["ontology"] = "ontology"


FunctionRid: typing_extensions.TypeAlias = core.RID
"""The unique resource identifier of a Function, useful for interacting with other Foundry APIs."""


class FunctionRidIdentifier(core.ModelBase):
    """Identifies a function by RID, including functions without a query API name."""

    rid: FunctionRid
    type: typing.Literal["rid"] = "rid"


FunctionVersion: typing_extensions.TypeAlias = str
"""
The version of the given Function, written `<major>.<minor>.<patch>-<tag>`, where `-<tag>` is optional.
Examples: `1.2.3`, `1.2.3-rc1`.
"""


class GetByRidQueriesBatchRequestElement(core.ModelBase):
    """GetByRidQueriesBatchRequestElement"""

    include_prerelease: typing.Optional[bool] = pydantic.Field(alias=str("includePrerelease"), default=None)  # type: ignore[literal-required]
    """
    When no version is specified and this flag is set to true, the latest version resolution will consider
    prerelease versions (e.g., 1.2.3-beta could be returned as the latest). When false, only stable
    versions are considered when determining the latest version.

    Defaults to false.
    """

    rid: FunctionRid
    version: typing.Optional[FunctionVersion] = None


class GetByRidQueriesBatchResponse(core.ModelBase):
    """GetByRidQueriesBatchResponse"""

    data: typing.List[Query]


GetExecutionResultResponse: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union["RunningExecution", "SucceededExecution"], pydantic.Field(discriminator="type")
]
"""Poll response for an async query execution."""


class GetResultExecutionRequest(core.ModelBase):
    """GetResultExecutionRequest"""

    branch: typing.Optional[core_models.FoundryBranch] = None
    """Branch supplied when starting execution, used to load ontology metadata for results."""

    timeout: typing.Optional[int] = None
    """
    Maximum time in seconds to hold the connection open while waiting
    for execution to complete. Default: 0 (immediate status check).
    Values above 280 are clamped to 280.
    """


IncludePrerelease: typing_extensions.TypeAlias = bool
"""
When resolving the latest version, whether prerelease versions are considered. Defaults to `false`,
except when `latestVersionResolution` is `PUBLISH_TIME`. Not supported together with `version`.
"""


LatestVersionResolution: typing_extensions.TypeAlias = typing.Literal[
    "PUBLISH_TIME", "SEMANTIC_VERSION"
]
"""Controls how latest version is resolved when `version` is omitted. Defaults to `SEMANTIC_VERSION`."""


class LengthConstraint(core.ModelBase):
    """LengthConstraint"""

    minimum_length: typing.Optional[int] = pydantic.Field(alias=str("minimumLength"), default=None)  # type: ignore[literal-required]
    maximum_length: typing.Optional[int] = pydantic.Field(alias=str("maximumLength"), default=None)  # type: ignore[literal-required]
    type: typing.Literal["length"] = "length"


class MapConstraint(core.ModelBase):
    """MapConstraint"""

    key_constraints: typing.List[ValueTypeConstraint] = pydantic.Field(alias=str("keyConstraints"))  # type: ignore[literal-required]
    value_constraints: typing.List[ValueTypeConstraint] = pydantic.Field(alias=str("valueConstraints"))  # type: ignore[literal-required]
    unique_values: bool = pydantic.Field(alias=str("uniqueValues"))  # type: ignore[literal-required]
    type: typing.Literal["map"] = "map"


class NullableConstraint(core.ModelBase):
    """NullableConstraint"""

    value: NullableConstraintValue
    type: typing.Literal["nullable"] = "nullable"


NullableConstraintValue: typing_extensions.TypeAlias = typing.Literal["NULLABLE", "NOT_NULLABLE"]
"""NullableConstraintValue"""


class OntologyInterfaceObjectSetType(core.ModelBase):
    """OntologyInterfaceObjectSetType"""

    interface_type_api_name: str = pydantic.Field(alias=str("interfaceTypeApiName"))  # type: ignore[literal-required]
    type: typing.Literal["interfaceObjectSet"] = "interfaceObjectSet"


class OntologyInterfaceObjectType(core.ModelBase):
    """OntologyInterfaceObjectType"""

    interface_type_api_name: str = pydantic.Field(alias=str("interfaceTypeApiName"))  # type: ignore[literal-required]
    type: typing.Literal["interfaceObject"] = "interfaceObject"


class OntologyObjectSetType(core.ModelBase):
    """OntologyObjectSetType"""

    object_type_api_name: ontologies_models.ObjectTypeApiName = pydantic.Field(alias=str("objectTypeApiName"))  # type: ignore[literal-required]
    type: typing.Literal["objectSet"] = "objectSet"


class OntologyObjectType(core.ModelBase):
    """OntologyObjectType"""

    object_type_api_name: ontologies_models.ObjectTypeApiName = pydantic.Field(alias=str("objectTypeApiName"))  # type: ignore[literal-required]
    type: typing.Literal["object"] = "object"


class Parameter(core.ModelBase):
    """Details about a parameter of a query."""

    description: typing.Optional[str] = None
    data_type: QueryDataType = pydantic.Field(alias=str("dataType"))  # type: ignore[literal-required]
    required: bool


ParameterId: typing_extensions.TypeAlias = str
"""
The unique identifier of the parameter. Parameters are used as inputs when an action or query is applied.
Parameters can be viewed and managed in the **Ontology Manager**.
"""


class Query(core.ModelBase):
    """Query"""

    api_name: QueryApiName = pydantic.Field(alias=str("apiName"))  # type: ignore[literal-required]
    description: typing.Optional[str] = None
    display_name: typing.Optional[core_models.DisplayName] = pydantic.Field(alias=str("displayName"), default=None)  # type: ignore[literal-required]
    parameters: typing.Dict[ParameterId, Parameter]
    output: QueryDataType
    rid: FunctionRid
    version: FunctionVersion
    type_references: typing.Optional[typing.Dict[TypeReferenceIdentifier, QueryDataType]] = pydantic.Field(alias=str("typeReferences"), default=None)  # type: ignore[literal-required]


QueryAggregationKeyType: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union[
        core_models.DateType,
        core_models.BooleanType,
        core_models.StringType,
        core_models.DoubleType,
        "QueryAggregationRangeType",
        core_models.IntegerType,
        core_models.TimestampType,
    ],
    pydantic.Field(discriminator="type"),
]
"""A union of all the types supported by query aggregation keys."""


QueryAggregationRangeSubType: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union[
        core_models.DateType,
        core_models.DoubleType,
        core_models.IntegerType,
        core_models.TimestampType,
    ],
    pydantic.Field(discriminator="type"),
]
"""A union of all the types supported by query aggregation ranges."""


class QueryAggregationRangeType(core.ModelBase):
    """QueryAggregationRangeType"""

    sub_type: QueryAggregationRangeSubType = pydantic.Field(alias=str("subType"))  # type: ignore[literal-required]
    type: typing.Literal["range"] = "range"


QueryAggregationValueType: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union[core_models.DateType, core_models.DoubleType, core_models.TimestampType],
    pydantic.Field(discriminator="type"),
]
"""A union of all the types supported by query aggregation keys."""


QueryApiName: typing_extensions.TypeAlias = str
"""The name of the Query in the API."""


class QueryArrayType(core.ModelBase):
    """QueryArrayType"""

    sub_type: QueryDataType = pydantic.Field(alias=str("subType"))  # type: ignore[literal-required]
    type: typing.Literal["array"] = "array"


QueryDataType: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union[
        core_models.DateType,
        "OntologyInterfaceObjectType",
        "QueryStructType",
        core_models.StringType,
        core_models.IntegerType,
        "ThreeDimensionalAggregation",
        core_models.FloatType,
        core_models.LongType,
        core_models.UnsupportedType,
        core_models.AttachmentType,
        "QueryArrayType",
        "OntologyObjectSetType",
        "TwoDimensionalAggregation",
        "QueryTypeReferenceType",
        core_models.TimestampType,
        "QuerySetType",
        core_models.VoidType,
        "EntrySetType",
        core_models.DoubleType,
        "QueryUnionType",
        core_models.GeoShapeType,
        core_models.BooleanType,
        core_models.MediaReferenceType,
        core_models.NullType,
        "ValueTypeReference",
        "OntologyInterfaceObjectSetType",
        "OntologyObjectType",
    ],
    pydantic.Field(discriminator="type"),
]
"""Query parameter and output types."""


QueryRuntimeErrorParameter: typing_extensions.TypeAlias = str
"""QueryRuntimeErrorParameter"""


class QuerySetType(core.ModelBase):
    """QuerySetType"""

    sub_type: QueryDataType = pydantic.Field(alias=str("subType"))  # type: ignore[literal-required]
    type: typing.Literal["set"] = "set"


class QueryStructField(core.ModelBase):
    """QueryStructField"""

    name: StructFieldName
    field_type: QueryDataType = pydantic.Field(alias=str("fieldType"))  # type: ignore[literal-required]


class QueryStructType(core.ModelBase):
    """QueryStructType"""

    fields: typing.List[QueryStructField]
    type: typing.Literal["struct"] = "struct"


class QueryTypeReferenceType(core.ModelBase):
    """
    A reference to a type that is defined in the `typeReferences` map of the enclosing Query.
    This enables support for recursive type definitions where a type may reference itself.
    """

    type_id: TypeReferenceIdentifier = pydantic.Field(alias=str("typeId"))  # type: ignore[literal-required]
    type: typing.Literal["typeReference"] = "typeReference"


class QueryUnionType(core.ModelBase):
    """QueryUnionType"""

    union_types: typing.List[QueryDataType] = pydantic.Field(alias=str("unionTypes"))  # type: ignore[literal-required]
    type: typing.Literal["union"] = "union"


class RangesConstraint(core.ModelBase):
    """RangesConstraint"""

    minimum_value: typing.Optional[typing.Any] = pydantic.Field(alias=str("minimumValue"), default=None)  # type: ignore[literal-required]
    maximum_value: typing.Optional[typing.Any] = pydantic.Field(alias=str("maximumValue"), default=None)  # type: ignore[literal-required]
    type: typing.Literal["range"] = "range"


class RegexConstraint(core.ModelBase):
    """RegexConstraint"""

    pattern: str
    partial_match: bool = pydantic.Field(alias=str("partialMatch"))  # type: ignore[literal-required]
    type: typing.Literal["regex"] = "regex"


class RidConstraint(core.ModelBase):
    """RidConstraint"""

    type: typing.Literal["rid"] = "rid"


class RunningExecution(core.ModelBase):
    """The query execution is still in progress."""

    type: typing.Literal["running"] = "running"


ScenarioRid: typing_extensions.TypeAlias = core.RID
"""The unique resource identifier of an ontology scenario."""


class StreamingExecuteEventsQueryRequest(core.ModelBase):
    """StreamingExecuteEventsQueryRequest"""

    ontology: typing.Optional[ontologies_models.OntologyIdentifier] = None
    """
    Optional ontology identifier (RID or API name). When provided, executes an ontology-scoped
    function. When omitted, executes a global function.
    """

    parameters: typing.Dict[ParameterId, typing.Optional[DataValue]]
    version: typing.Optional[FunctionVersion] = None
    """The version of the query to execute. When used with `branch`, the specified version must exist on the branch."""

    branch: typing.Optional[core_models.FoundryBranch] = None
    """
    The Foundry branch to execute the query from. If not specified, the default branch is used.
    When provided without `version`, the latest version on this branch is used.
    When provided with `version`, the specified version must exist on the branch.
    """

    latest_version_resolution: typing.Optional[LatestVersionResolution] = pydantic.Field(alias=str("latestVersionResolution"), default=None)  # type: ignore[literal-required]
    include_prerelease: typing.Optional[IncludePrerelease] = pydantic.Field(alias=str("includePrerelease"), default=None)  # type: ignore[literal-required]


class StreamingExecuteQueryRequest(core.ModelBase):
    """StreamingExecuteQueryRequest"""

    ontology: typing.Optional[ontologies_models.OntologyIdentifier] = None
    """
    Optional ontology identifier (RID or API name). When provided, executes an ontology-scoped
    function. When omitted, executes a global function.
    """

    parameters: typing.Dict[ParameterId, typing.Optional[DataValue]]
    version: typing.Optional[FunctionVersion] = None
    """The version of the query to execute. When used with `branch`, the specified version must exist on the branch."""

    branch: typing.Optional[core_models.FoundryBranch] = None
    """
    The Foundry branch to execute the query from. If not specified, the default branch is used.
    When provided without `version`, the latest version on this branch is used.
    When provided with `version`, the specified version must exist on the branch.
    """

    latest_version_resolution: typing.Optional[LatestVersionResolution] = pydantic.Field(alias=str("latestVersionResolution"), default=None)  # type: ignore[literal-required]
    include_prerelease: typing.Optional[IncludePrerelease] = pydantic.Field(alias=str("includePrerelease"), default=None)  # type: ignore[literal-required]


StreamingExecuteQueryResponse: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union["StreamingQueryData", "StreamingQueryError"], pydantic.Field(discriminator="type")
]
"""A single message in a streaming Query execution response. Each message contains either a data batch or an error."""


class StreamingQueryData(core.ModelBase):
    """A batch of query results."""

    value: DataValue
    type: typing.Literal["data"] = "data"


class StreamingQueryError(core.ModelBase):
    """An error that occurred during query execution."""

    error_code: str = pydantic.Field(alias=str("errorCode"))  # type: ignore[literal-required]
    error_name: str = pydantic.Field(alias=str("errorName"))  # type: ignore[literal-required]
    error_instance_id: str = pydantic.Field(alias=str("errorInstanceId"))  # type: ignore[literal-required]
    error_description: typing.Optional[str] = pydantic.Field(alias=str("errorDescription"), default=None)  # type: ignore[literal-required]
    parameters: typing.Dict[str, typing.Any]
    type: typing.Literal["error"] = "error"


class StructConstraint(core.ModelBase):
    """StructConstraint"""

    fields: typing.Dict[StructFieldApiName, ValueTypeApiName]
    type: typing.Literal["struct"] = "struct"


StructFieldApiName: typing_extensions.TypeAlias = str
"""StructFieldApiName"""


StructFieldName: typing_extensions.TypeAlias = str
"""The name of a field in a `Struct`."""


class StructV1Constraint(core.ModelBase):
    """StructV1Constraint"""

    fields: typing.Dict[StructFieldApiName, ValueTypeConstraint]
    type: typing.Literal["structV1"] = "structV1"


class SucceededExecution(core.ModelBase):
    """The query execution completed successfully."""

    value: DataValue
    type: typing.Literal["succeeded"] = "succeeded"


class ThreeDimensionalAggregation(core.ModelBase):
    """ThreeDimensionalAggregation"""

    key_type: QueryAggregationKeyType = pydantic.Field(alias=str("keyType"))  # type: ignore[literal-required]
    value_type: TwoDimensionalAggregation = pydantic.Field(alias=str("valueType"))  # type: ignore[literal-required]
    type: typing.Literal["threeDimensionalAggregation"] = "threeDimensionalAggregation"


TransactionId: typing_extensions.TypeAlias = str
"""The ID identifying a transaction."""


class TwoDimensionalAggregation(core.ModelBase):
    """TwoDimensionalAggregation"""

    key_type: QueryAggregationKeyType = pydantic.Field(alias=str("keyType"))  # type: ignore[literal-required]
    value_type: QueryAggregationValueType = pydantic.Field(alias=str("valueType"))  # type: ignore[literal-required]
    type: typing.Literal["twoDimensionalAggregation"] = "twoDimensionalAggregation"


TypeReferenceIdentifier: typing_extensions.TypeAlias = str
"""
The unique identifier of a type reference. This identifier is used to look up the
type definition in the `typeReferences` map of the enclosing Query.
"""


class UuidConstraint(core.ModelBase):
    """UuidConstraint"""

    type: typing.Literal["uuid"] = "uuid"


class ValueType(core.ModelBase):
    """ValueType"""

    rid: ValueTypeRid
    version: ValueTypeVersion
    version_id: ValueTypeVersionId = pydantic.Field(alias=str("versionId"))  # type: ignore[literal-required]
    api_name: ValueTypeApiName = pydantic.Field(alias=str("apiName"))  # type: ignore[literal-required]
    display_name: core_models.DisplayName = pydantic.Field(alias=str("displayName"))  # type: ignore[literal-required]
    description: typing.Optional[ValueTypeDescription] = None
    base_type: typing.Optional[ValueTypeDataType] = pydantic.Field(alias=str("baseType"), default=None)  # type: ignore[literal-required]
    constraints: typing.List[ValueTypeConstraint]


ValueTypeApiName: typing_extensions.TypeAlias = str
"""The registered API name for the value type."""


ValueTypeConstraint: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union[
        "StructConstraint",
        "StructV1Constraint",
        "RegexConstraint",
        "NullableConstraint",
        "ArrayConstraint",
        "LengthConstraint",
        "RangesConstraint",
        "RidConstraint",
        "MapConstraint",
        "UuidConstraint",
        "EnumConstraint",
    ],
    pydantic.Field(discriminator="type"),
]
"""ValueTypeConstraint"""


ValueTypeDataType: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union[
        "ValueTypeDataTypeDateType",
        "ValueTypeDataTypeStructType",
        "ValueTypeDataTypeStringType",
        "ValueTypeDataTypeByteType",
        "ValueTypeDataTypeDoubleType",
        "ValueTypeDataTypeOptionalType",
        "ValueTypeDataTypeIntegerType",
        "ValueTypeDataTypeUnionType",
        "ValueTypeDataTypeFloatType",
        "ValueTypeDataTypeLongType",
        "ValueTypeDataTypeBooleanType",
        "ValueTypeDataTypeArrayType",
        "ValueTypeDataTypeBinaryType",
        "ValueTypeDataTypeValueTypeReference",
        "ValueTypeDataTypeShortType",
        "ValueTypeDataTypeDecimalType",
        "ValueTypeDataTypeMapType",
        "ValueTypeDataTypeTimestampType",
    ],
    pydantic.Field(discriminator="type"),
]
"""The underlying base type of a value type."""


class ValueTypeDataTypeArrayType(core.ModelBase):
    """ValueTypeDataTypeArrayType"""

    sub_type: ValueTypeDataType = pydantic.Field(alias=str("subType"))  # type: ignore[literal-required]
    type: typing.Literal["array"] = "array"


class ValueTypeDataTypeBinaryType(core.ModelBase):
    """ValueTypeDataTypeBinaryType"""

    type: typing.Literal["binary"] = "binary"


class ValueTypeDataTypeBooleanType(core.ModelBase):
    """ValueTypeDataTypeBooleanType"""

    type: typing.Literal["boolean"] = "boolean"


class ValueTypeDataTypeByteType(core.ModelBase):
    """ValueTypeDataTypeByteType"""

    type: typing.Literal["byte"] = "byte"


class ValueTypeDataTypeDateType(core.ModelBase):
    """ValueTypeDataTypeDateType"""

    type: typing.Literal["date"] = "date"


class ValueTypeDataTypeDecimalType(core.ModelBase):
    """ValueTypeDataTypeDecimalType"""

    type: typing.Literal["decimal"] = "decimal"


class ValueTypeDataTypeDoubleType(core.ModelBase):
    """ValueTypeDataTypeDoubleType"""

    type: typing.Literal["double"] = "double"


class ValueTypeDataTypeFloatType(core.ModelBase):
    """ValueTypeDataTypeFloatType"""

    type: typing.Literal["float"] = "float"


class ValueTypeDataTypeIntegerType(core.ModelBase):
    """ValueTypeDataTypeIntegerType"""

    type: typing.Literal["integer"] = "integer"


class ValueTypeDataTypeLongType(core.ModelBase):
    """ValueTypeDataTypeLongType"""

    type: typing.Literal["long"] = "long"


class ValueTypeDataTypeMapType(core.ModelBase):
    """ValueTypeDataTypeMapType"""

    key_type: ValueTypeDataType = pydantic.Field(alias=str("keyType"))  # type: ignore[literal-required]
    value_type: ValueTypeDataType = pydantic.Field(alias=str("valueType"))  # type: ignore[literal-required]
    type: typing.Literal["map"] = "map"


class ValueTypeDataTypeOptionalType(core.ModelBase):
    """ValueTypeDataTypeOptionalType"""

    wrapped_type: ValueTypeDataType = pydantic.Field(alias=str("wrappedType"))  # type: ignore[literal-required]
    type: typing.Literal["optional"] = "optional"


class ValueTypeDataTypeShortType(core.ModelBase):
    """ValueTypeDataTypeShortType"""

    type: typing.Literal["short"] = "short"


class ValueTypeDataTypeStringType(core.ModelBase):
    """ValueTypeDataTypeStringType"""

    type: typing.Literal["string"] = "string"


class ValueTypeDataTypeStructElement(core.ModelBase):
    """ValueTypeDataTypeStructElement"""

    name: ValueTypeDataTypeStructFieldIdentifier
    field_type: ValueTypeDataType = pydantic.Field(alias=str("fieldType"))  # type: ignore[literal-required]


ValueTypeDataTypeStructFieldIdentifier: typing_extensions.TypeAlias = str
"""ValueTypeDataTypeStructFieldIdentifier"""


class ValueTypeDataTypeStructType(core.ModelBase):
    """ValueTypeDataTypeStructType"""

    fields: typing.List[ValueTypeDataTypeStructElement]
    type: typing.Literal["struct"] = "struct"


class ValueTypeDataTypeTimestampType(core.ModelBase):
    """ValueTypeDataTypeTimestampType"""

    type: typing.Literal["timestamp"] = "timestamp"


class ValueTypeDataTypeUnionType(core.ModelBase):
    """ValueTypeDataTypeUnionType"""

    member_types: typing.List[ValueTypeDataType] = pydantic.Field(alias=str("memberTypes"))  # type: ignore[literal-required]
    type: typing.Literal["union"] = "union"


class ValueTypeDataTypeValueTypeReference(core.ModelBase):
    """ValueTypeDataTypeValueTypeReference"""

    rid: ValueTypeRid
    version_id: ValueTypeVersionId = pydantic.Field(alias=str("versionId"))  # type: ignore[literal-required]
    type: typing.Literal["valueTypeReference"] = "valueTypeReference"


ValueTypeDescription: typing_extensions.TypeAlias = str
"""A description of the value type."""


class ValueTypeReference(core.ModelBase):
    """A reference to a value type that has been registered in the Ontology."""

    rid: ValueTypeRid
    version_id: ValueTypeVersionId = pydantic.Field(alias=str("versionId"))  # type: ignore[literal-required]
    type: typing.Literal["valueTypeReference"] = "valueTypeReference"


ValueTypeRid: typing_extensions.TypeAlias = core.RID
"""The RID of a value type that has been registered in the Ontology."""


ValueTypeVersion: typing_extensions.TypeAlias = str
"""The version of a value type that has been registered in the Ontology."""


ValueTypeVersionId: typing_extensions.TypeAlias = core.UUID
"""The version ID of a value type that has been registered in the Ontology."""


class VersionId(core.ModelBase):
    """VersionId"""

    rid: ValueTypeRid
    version: ValueTypeVersion
    version_id: ValueTypeVersionId = pydantic.Field(alias=str("versionId"))  # type: ignore[literal-required]
    api_name: ValueTypeApiName = pydantic.Field(alias=str("apiName"))  # type: ignore[literal-required]
    display_name: core_models.DisplayName = pydantic.Field(alias=str("displayName"))  # type: ignore[literal-required]
    description: typing.Optional[ValueTypeDescription] = None
    base_type: typing.Optional[ValueTypeDataType] = pydantic.Field(alias=str("baseType"), default=None)  # type: ignore[literal-required]
    constraints: typing.List[ValueTypeConstraint]


core.resolve_forward_references_in_module(__name__)

__all__ = [
    "ArrayConstraint",
    "CancelExecutionResponse",
    "DataValue",
    "EntrySetType",
    "EnumConstraint",
    "ExecuteAsyncQueryRequest",
    "ExecuteAsyncV2QueryRequest",
    "ExecuteQueryAsyncResponse",
    "ExecuteQueryRequest",
    "ExecuteQueryResponse",
    "ExecutionCompleted",
    "ExecutionId",
    "ExecutionSubmitted",
    "FunctionIdentifier",
    "FunctionOntologyIdentifier",
    "FunctionRid",
    "FunctionRidIdentifier",
    "FunctionVersion",
    "GetByRidQueriesBatchRequestElement",
    "GetByRidQueriesBatchResponse",
    "GetExecutionResultResponse",
    "GetResultExecutionRequest",
    "IncludePrerelease",
    "LatestVersionResolution",
    "LengthConstraint",
    "MapConstraint",
    "NullableConstraint",
    "NullableConstraintValue",
    "OntologyInterfaceObjectSetType",
    "OntologyInterfaceObjectType",
    "OntologyObjectSetType",
    "OntologyObjectType",
    "Parameter",
    "ParameterId",
    "Query",
    "QueryAggregationKeyType",
    "QueryAggregationRangeSubType",
    "QueryAggregationRangeType",
    "QueryAggregationValueType",
    "QueryApiName",
    "QueryArrayType",
    "QueryDataType",
    "QueryRuntimeErrorParameter",
    "QuerySetType",
    "QueryStructField",
    "QueryStructType",
    "QueryTypeReferenceType",
    "QueryUnionType",
    "RangesConstraint",
    "RegexConstraint",
    "RidConstraint",
    "RunningExecution",
    "ScenarioRid",
    "StreamingExecuteEventsQueryRequest",
    "StreamingExecuteQueryRequest",
    "StreamingExecuteQueryResponse",
    "StreamingQueryData",
    "StreamingQueryError",
    "StructConstraint",
    "StructFieldApiName",
    "StructFieldName",
    "StructV1Constraint",
    "SucceededExecution",
    "ThreeDimensionalAggregation",
    "TransactionId",
    "TwoDimensionalAggregation",
    "TypeReferenceIdentifier",
    "UuidConstraint",
    "ValueType",
    "ValueTypeApiName",
    "ValueTypeConstraint",
    "ValueTypeDataType",
    "ValueTypeDataTypeArrayType",
    "ValueTypeDataTypeBinaryType",
    "ValueTypeDataTypeBooleanType",
    "ValueTypeDataTypeByteType",
    "ValueTypeDataTypeDateType",
    "ValueTypeDataTypeDecimalType",
    "ValueTypeDataTypeDoubleType",
    "ValueTypeDataTypeFloatType",
    "ValueTypeDataTypeIntegerType",
    "ValueTypeDataTypeLongType",
    "ValueTypeDataTypeMapType",
    "ValueTypeDataTypeOptionalType",
    "ValueTypeDataTypeShortType",
    "ValueTypeDataTypeStringType",
    "ValueTypeDataTypeStructElement",
    "ValueTypeDataTypeStructFieldIdentifier",
    "ValueTypeDataTypeStructType",
    "ValueTypeDataTypeTimestampType",
    "ValueTypeDataTypeUnionType",
    "ValueTypeDataTypeValueTypeReference",
    "ValueTypeDescription",
    "ValueTypeReference",
    "ValueTypeRid",
    "ValueTypeVersion",
    "ValueTypeVersionId",
    "VersionId",
]
