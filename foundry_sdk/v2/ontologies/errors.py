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
from foundry_sdk.v2.ontologies import models as ontologies_models


class ActionContainsDuplicateEditsParameters(typing_extensions.TypedDict):
    """The given action request has multiple edits on the same object."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class ActionContainsDuplicateEdits(errors.ConflictError):
    name: typing.Literal["ActionContainsDuplicateEdits"]
    parameters: ActionContainsDuplicateEditsParameters
    error_instance_id: str


class ActionDidNotReturnValueParameters(typing_extensions.TypedDict):
    """The action declares a required return value, but the function backing it did not return one. No edits were applied."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    functionRid: ontologies_models.FunctionRid
    functionVersion: ontologies_models.FunctionVersion


@dataclass
class ActionDidNotReturnValue(errors.BadRequestError):
    name: typing.Literal["ActionDidNotReturnValue"]
    parameters: ActionDidNotReturnValueParameters
    error_instance_id: str


class ActionEditedPropertiesNotFoundParameters(typing_extensions.TypedDict):
    """
    Actions attempted to edit properties that could not be found on the object type.
    Please contact the Ontology administrator to resolve this issue.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class ActionEditedPropertiesNotFound(errors.BadRequestError):
    name: typing.Literal["ActionEditedPropertiesNotFound"]
    parameters: ActionEditedPropertiesNotFoundParameters
    error_instance_id: str


class ActionEditsNotSupportedWithMarketplaceParameters(typing_extensions.TypedDict):
    """Returning action edits is not supported when using marketplace bindings."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class ActionEditsNotSupportedWithMarketplace(errors.BadRequestError):
    name: typing.Literal["ActionEditsNotSupportedWithMarketplace"]
    parameters: ActionEditsNotSupportedWithMarketplaceParameters
    error_instance_id: str


class ActionEditsReadOnlyEntityParameters(typing_extensions.TypedDict):
    """The given action request performs edits on a type that is read-only or does not allow edits."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    entityTypeRid: typing_extensions.NotRequired[ontologies_models.ObjectTypeRid]


@dataclass
class ActionEditsReadOnlyEntity(errors.BadRequestError):
    name: typing.Literal["ActionEditsReadOnlyEntity"]
    parameters: ActionEditsReadOnlyEntityParameters
    error_instance_id: str


class ActionNotFoundParameters(typing_extensions.TypedDict):
    """The action is not found, or the user does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    actionRid: ontologies_models.ActionRid


@dataclass
class ActionNotFound(errors.NotFoundError):
    name: typing.Literal["ActionNotFound"]
    parameters: ActionNotFoundParameters
    error_instance_id: str


class ActionParameterInterfaceTypeNotFoundParameters(typing_extensions.TypedDict):
    """The parameter references an interface type that could not be found, or the client token does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    parameterId: ontologies_models.ParameterId


@dataclass
class ActionParameterInterfaceTypeNotFound(errors.NotFoundError):
    name: typing.Literal["ActionParameterInterfaceTypeNotFound"]
    parameters: ActionParameterInterfaceTypeNotFoundParameters
    error_instance_id: str


class ActionParameterObjectNotFoundParameters(typing_extensions.TypedDict):
    """The parameter object reference or parameter default value is not found, or the client token does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    parameterId: ontologies_models.ParameterId


@dataclass
class ActionParameterObjectNotFound(errors.NotFoundError):
    name: typing.Literal["ActionParameterObjectNotFound"]
    parameters: ActionParameterObjectNotFoundParameters
    error_instance_id: str


class ActionParameterObjectTypeNotFoundParameters(typing_extensions.TypedDict):
    """The parameter references an object type that could not be found, or the client token does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    parameterId: ontologies_models.ParameterId


@dataclass
class ActionParameterObjectTypeNotFound(errors.NotFoundError):
    name: typing.Literal["ActionParameterObjectTypeNotFound"]
    parameters: ActionParameterObjectTypeNotFoundParameters
    error_instance_id: str


class ActionTypeNotFoundParameters(typing_extensions.TypedDict):
    """The action type is not found, or the user does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    actionType: typing_extensions.NotRequired[ontologies_models.ActionTypeApiName]
    rid: typing_extensions.NotRequired[ontologies_models.ActionTypeRid]


@dataclass
class ActionTypeNotFound(errors.NotFoundError):
    name: typing.Literal["ActionTypeNotFound"]
    parameters: ActionTypeNotFoundParameters
    error_instance_id: str


class ActionValidationFailedParameters(typing_extensions.TypedDict):
    """
    The validation failed for the given action parameters. Please use the `validateAction` endpoint for more
    details.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    actionType: ontologies_models.ActionTypeApiName


@dataclass
class ActionValidationFailed(errors.BadRequestError):
    name: typing.Literal["ActionValidationFailed"]
    parameters: ActionValidationFailedParameters
    error_instance_id: str


class AggregationAccuracyNotSupportedParameters(typing_extensions.TypedDict):
    """
    The given aggregation cannot be performed with the requested accuracy.
    Try allowing approximate results or adjust your aggregation request.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class AggregationAccuracyNotSupported(errors.BadRequestError):
    name: typing.Literal["AggregationAccuracyNotSupported"]
    parameters: AggregationAccuracyNotSupportedParameters
    error_instance_id: str


class AggregationDepthExceededLimitParameters(typing_extensions.TypedDict):
    """
    The aggregation request contains too many levels of nested groupings. This can be fixed by reducing the
    number of nested groupings in your request.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    depth: int
    depthLimit: int


@dataclass
class AggregationDepthExceededLimit(errors.BadRequestError):
    name: typing.Literal["AggregationDepthExceededLimit"]
    parameters: AggregationDepthExceededLimitParameters
    error_instance_id: str


class AggregationGroupCountExceededLimitParameters(typing_extensions.TypedDict):
    """
    The number of groups in the aggregations grouping exceeded the allowed limit. This can typically be fixed by
    adjusting your query to reduce the number of groups created by your aggregation. For instance:
    - If you are using multiple `groupBy` clauses, try reducing the number of clauses.
    - If you are using a `groupBy` clause with a high cardinality property, try filtering the data first
      to reduce the number of groups.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    groupsCount: typing_extensions.NotRequired[int]
    groupsLimit: typing_extensions.NotRequired[int]


@dataclass
class AggregationGroupCountExceededLimit(errors.BadRequestError):
    name: typing.Literal["AggregationGroupCountExceededLimit"]
    parameters: AggregationGroupCountExceededLimitParameters
    error_instance_id: str


class AggregationMemoryExceededLimitParameters(typing_extensions.TypedDict):
    """
    The amount of memory used in the request exceeded the limit. This can typically be fixed by
    adjusting your query to reduce the number of groups created by your aggregation. For instance:
    - If you are using multiple `groupBy` clauses, try reducing the number of clauses.
    - If you are using a `groupBy` clause with a high cardinality property, try filtering the data first
      to reduce the number of groups.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    memoryUsedBytes: typing_extensions.NotRequired[str]
    memoryLimitBytes: str


@dataclass
class AggregationMemoryExceededLimit(errors.BadRequestError):
    name: typing.Literal["AggregationMemoryExceededLimit"]
    parameters: AggregationMemoryExceededLimitParameters
    error_instance_id: str


class AggregationMetricNotSupportedParameters(typing_extensions.TypedDict):
    """
    The requested aggregation metric is not supported by the storage backend.
    Consider migrating queried object types to Object Storage V2. See
    https://www.palantir.com/docs/foundry/object-backend/osv1-osv2-migration
    for more details.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    metricType: str


@dataclass
class AggregationMetricNotSupported(errors.BadRequestError):
    name: typing.Literal["AggregationMetricNotSupported"]
    parameters: AggregationMetricNotSupportedParameters
    error_instance_id: str


class AggregationMetricsNotFoundParameters(typing_extensions.TypedDict):
    """
    Metric orderings in a specific nested aggregation reference metrics that are not defined in the `metrics` of the
    same sub-aggregation.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    subAggregationPath: typing.List[str]
    """The names of the sub-aggregations from the root to the sub-aggregation with the orderings."""

    metricNames: typing.List[str]
    """The metric names referenced by orderings that are not defined in the sub-aggregation's `metrics`."""


@dataclass
class AggregationMetricsNotFound(errors.BadRequestError):
    name: typing.Literal["AggregationMetricsNotFound"]
    parameters: AggregationMetricsNotFoundParameters
    error_instance_id: str


class AggregationNestedObjectSetSizeExceededLimitParameters(typing_extensions.TypedDict):
    """
    A nested object set within the aggregation exceeded the allowed limit.
    This can be fixed by aggregating over fewer objects, such as by applying a filter.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectsCount: int
    objectsLimit: int


@dataclass
class AggregationNestedObjectSetSizeExceededLimit(errors.BadRequestError):
    name: typing.Literal["AggregationNestedObjectSetSizeExceededLimit"]
    parameters: AggregationNestedObjectSetSizeExceededLimitParameters
    error_instance_id: str


class ApplyActionAlreadyCompletedParameters(typing_extensions.TypedDict):
    """
    An earlier request with the same `idempotencyKey` already succeeded, so the action was not applied again.
    `actionRid` is the `operationId` of the earlier request.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    idempotencyKey: ontologies_models.IdempotencyKey
    actionRid: ontologies_models.ActionRid


@dataclass
class ApplyActionAlreadyCompleted(errors.ConflictError):
    name: typing.Literal["ApplyActionAlreadyCompleted"]
    parameters: ApplyActionAlreadyCompletedParameters
    error_instance_id: str


class ApplyActionAlreadyStartedParameters(typing_extensions.TypedDict):
    """
    An earlier request with the same `idempotencyKey` is still being processed, so the action was not applied again.
    Retry later with the same key to learn whether the earlier request succeeded.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    idempotencyKey: ontologies_models.IdempotencyKey
    actionRid: ontologies_models.ActionRid


@dataclass
class ApplyActionAlreadyStarted(errors.ConflictError):
    name: typing.Literal["ApplyActionAlreadyStarted"]
    parameters: ApplyActionAlreadyStartedParameters
    error_instance_id: str


class ApplyActionFailedParameters(typing_extensions.TypedDict):

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class ApplyActionFailed(errors.BadRequestError):
    name: typing.Literal["ApplyActionFailed"]
    parameters: ApplyActionFailedParameters
    error_instance_id: str


class AttachmentNotFoundParameters(typing_extensions.TypedDict):
    """
    The requested attachment is not found, or the client token does not have access to it.
    Attachments that are not attached to any objects are deleted after two weeks.
    Attachments that have not been attached to an object can only be viewed by the user who uploaded them.
    Attachments that have been attached to an object can be viewed by users who can view the object.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    attachmentRid: typing_extensions.NotRequired[ontologies_models.AttachmentRid]


@dataclass
class AttachmentNotFound(errors.NotFoundError):
    name: typing.Literal["AttachmentNotFound"]
    parameters: AttachmentNotFoundParameters
    error_instance_id: str


class AttachmentRidAlreadyExistsParameters(typing_extensions.TypedDict):
    """The provided attachment RID already exists and cannot be overwritten."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    attachmentRid: ontologies_models.AttachmentRid


@dataclass
class AttachmentRidAlreadyExists(errors.NotFoundError):
    name: typing.Literal["AttachmentRidAlreadyExists"]
    parameters: AttachmentRidAlreadyExistsParameters
    error_instance_id: str


class AttachmentSizeExceededLimitParameters(typing_extensions.TypedDict):
    """
    The file is too large to be uploaded as an attachment.
    The maximum attachment size is 200MB.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    fileSizeBytes: str
    fileLimitBytes: str


@dataclass
class AttachmentSizeExceededLimit(errors.BadRequestError):
    name: typing.Literal["AttachmentSizeExceededLimit"]
    parameters: AttachmentSizeExceededLimitParameters
    error_instance_id: str


class BranchNotSupportedWithMarketplaceQueryParameters(typing_extensions.TypedDict):
    """The branch parameter is not supported when executing queries with marketplace bindings."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class BranchNotSupportedWithMarketplaceQuery(errors.BadRequestError):
    name: typing.Literal["BranchNotSupportedWithMarketplaceQuery"]
    parameters: BranchNotSupportedWithMarketplaceQueryParameters
    error_instance_id: str


class CipherChannelNotFoundParameters(typing_extensions.TypedDict):
    """
    The Cipher Channel was not found.
    It either does not exist, or you do not have permission to see it.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    cipherChannel: core.RID


@dataclass
class CipherChannelNotFound(errors.NotFoundError):
    name: typing.Literal["CipherChannelNotFound"]
    parameters: CipherChannelNotFoundParameters
    error_instance_id: str


class CipherChannelNotResolvableParameters(typing_extensions.TypedDict):
    """
    A Cipher Channel could not be resolved for encryption under the requested
    cipherChannelStrategy. Depending on the strategy, this means the object has no existing
    encrypted value and/or the property has no default Cipher Channel configured.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectType: ontologies_models.ObjectTypeApiName
    property: ontologies_models.PropertyApiName
    strategy: str


@dataclass
class CipherChannelNotResolvable(errors.BadRequestError):
    name: typing.Literal["CipherChannelNotResolvable"]
    parameters: CipherChannelNotResolvableParameters
    error_instance_id: str


class CompositePrimaryKeyNotSupportedParameters(typing_extensions.TypedDict):
    """
    Primary keys consisting of multiple properties are not supported by this API. If you need support for this,
    please reach out to Palantir Support.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectType: ontologies_models.ObjectTypeApiName
    primaryKey: typing.List[ontologies_models.PropertyApiName]


@dataclass
class CompositePrimaryKeyNotSupported(errors.BadRequestError):
    name: typing.Literal["CompositePrimaryKeyNotSupported"]
    parameters: CompositePrimaryKeyNotSupportedParameters
    error_instance_id: str


class ConsistentSnapshotErrorParameters(typing_extensions.TypedDict):
    """
    An Ontology objects read failed because the Ontology snapshot snapshot used for consistent reads became
    stale. Retrying the request typically resolves this.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class ConsistentSnapshotError(errors.ConflictError):
    name: typing.Literal["ConsistentSnapshotError"]
    parameters: ConsistentSnapshotErrorParameters
    error_instance_id: str


class DefaultAndNullGroupsNotSupportedParameters(typing_extensions.TypedDict):
    """Exact match groupBy clause cannot specify a default value and allow null values."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class DefaultAndNullGroupsNotSupported(errors.BadRequestError):
    name: typing.Literal["DefaultAndNullGroupsNotSupported"]
    parameters: DefaultAndNullGroupsNotSupportedParameters
    error_instance_id: str


class DerivedPropertyApiNamesNotUniqueParameters(typing_extensions.TypedDict):
    """At least one of the requested derived property API names already exist on the object set."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    derivedPropertyApiNames: typing.List[ontologies_models.DerivedPropertyApiName]


@dataclass
class DerivedPropertyApiNamesNotUnique(errors.BadRequestError):
    name: typing.Literal["DerivedPropertyApiNamesNotUnique"]
    parameters: DerivedPropertyApiNamesNotUniqueParameters
    error_instance_id: str


class DistinctEnumValuesExceededLimitParameters(typing_extensions.TypedDict):
    """An enum time series contained too many distinct enum values. Check that the time series sync is using the correct value column."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    maxDistinctValues: typing_extensions.NotRequired[int]


@dataclass
class DistinctEnumValuesExceededLimit(errors.BadRequestError):
    name: typing.Literal["DistinctEnumValuesExceededLimit"]
    parameters: DistinctEnumValuesExceededLimitParameters
    error_instance_id: str


class DuplicateOrderByParameters(typing_extensions.TypedDict):
    """The requested sort order includes duplicate properties."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    properties: typing.List[ontologies_models.PropertyApiName]


@dataclass
class DuplicateOrderBy(errors.BadRequestError):
    name: typing.Literal["DuplicateOrderBy"]
    parameters: DuplicateOrderByParameters
    error_instance_id: str


class EditObjectPermissionDeniedParameters(typing_extensions.TypedDict):
    """The user does not have permission to edit this `ObjectType`."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class EditObjectPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["EditObjectPermissionDenied"]
    parameters: EditObjectPermissionDeniedParameters
    error_instance_id: str


class FunctionEncounteredUserFacingErrorParameters(typing_extensions.TypedDict):
    """
    The authored function failed to execute because of a user induced error. The message argument
    is meant to be displayed to the user.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    functionRid: ontologies_models.FunctionRid
    functionVersion: ontologies_models.FunctionVersion
    message: str


@dataclass
class FunctionEncounteredUserFacingError(errors.BadRequestError):
    name: typing.Literal["FunctionEncounteredUserFacingError"]
    parameters: FunctionEncounteredUserFacingErrorParameters
    error_instance_id: str


class FunctionExecutionFailedParameters(typing_extensions.TypedDict):

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    functionRid: ontologies_models.FunctionRid
    functionVersion: ontologies_models.FunctionVersion
    message: typing_extensions.NotRequired[str]
    stacktrace: typing_extensions.NotRequired[str]


@dataclass
class FunctionExecutionFailed(errors.BadRequestError):
    name: typing.Literal["FunctionExecutionFailed"]
    parameters: FunctionExecutionFailedParameters
    error_instance_id: str


class FunctionExecutionTimedOutParameters(typing_extensions.TypedDict):

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    functionRid: ontologies_models.FunctionRid
    functionVersion: ontologies_models.FunctionVersion


@dataclass
class FunctionExecutionTimedOut(errors.BadRequestError):
    name: typing.Literal["FunctionExecutionTimedOut"]
    parameters: FunctionExecutionTimedOutParameters
    error_instance_id: str


class FunctionInvalidInputParameters(typing_extensions.TypedDict):

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    functionRid: ontologies_models.FunctionRid
    functionVersion: ontologies_models.FunctionVersion


@dataclass
class FunctionInvalidInput(errors.BadRequestError):
    name: typing.Literal["FunctionInvalidInput"]
    parameters: FunctionInvalidInputParameters
    error_instance_id: str


class FunctionNotSupportedWithTransactionParameters(typing_extensions.TypedDict):
    """The function runtime does not support execution with a transaction."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    functionRid: ontologies_models.FunctionRid
    functionVersion: ontologies_models.FunctionVersion
    message: str


@dataclass
class FunctionNotSupportedWithTransaction(errors.BadRequestError):
    name: typing.Literal["FunctionNotSupportedWithTransaction"]
    parameters: FunctionNotSupportedWithTransactionParameters
    error_instance_id: str


class HighScaleComputationNotEnabledParameters(typing_extensions.TypedDict):
    """High-scale compute was required for this Ontology query but is not enabled on this enrollment."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class HighScaleComputationNotEnabled(errors.InternalServerError):
    name: typing.Literal["HighScaleComputationNotEnabled"]
    parameters: HighScaleComputationNotEnabledParameters
    error_instance_id: str


class IncompatibleNestedObjectSetParameters(typing_extensions.TypedDict):
    """
    A wrapper object set type is incompatible with one or more of the nested object set types.
    For example, an interfaceLinkSearchAround object set wrapping a non-interface object set.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class IncompatibleNestedObjectSet(errors.BadRequestError):
    name: typing.Literal["IncompatibleNestedObjectSet"]
    parameters: IncompatibleNestedObjectSetParameters
    error_instance_id: str


class InterfaceBasedObjectSetNotSupportedParameters(typing_extensions.TypedDict):
    """The requested object set type is not supported for interface-based object sets."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class InterfaceBasedObjectSetNotSupported(errors.BadRequestError):
    name: typing.Literal["InterfaceBasedObjectSetNotSupported"]
    parameters: InterfaceBasedObjectSetNotSupportedParameters
    error_instance_id: str


class InterfaceLinkTypeNotFoundParameters(typing_extensions.TypedDict):
    """The requested interface link type is not found, or the client token does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    interfaceTypeApiName: typing_extensions.NotRequired[ontologies_models.InterfaceTypeApiName]
    interfaceTypeRid: typing_extensions.NotRequired[ontologies_models.InterfaceTypeRid]
    interfaceLinkTypeApiName: typing_extensions.NotRequired[
        ontologies_models.InterfaceLinkTypeApiName
    ]
    interfaceLinkTypeRid: typing_extensions.NotRequired[ontologies_models.InterfaceLinkTypeRid]


@dataclass
class InterfaceLinkTypeNotFound(errors.NotFoundError):
    name: typing.Literal["InterfaceLinkTypeNotFound"]
    parameters: InterfaceLinkTypeNotFoundParameters
    error_instance_id: str


class InterfacePropertiesHaveDifferentIdsParameters(typing_extensions.TypedDict):
    """Properties used in ordering must have the same ids."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    properties: typing.List[ontologies_models.InterfacePropertyApiName]


@dataclass
class InterfacePropertiesHaveDifferentIds(errors.BadRequestError):
    name: typing.Literal["InterfacePropertiesHaveDifferentIds"]
    parameters: InterfacePropertiesHaveDifferentIdsParameters
    error_instance_id: str


class InterfacePropertiesNotFoundParameters(typing_extensions.TypedDict):
    """The requested interface property types are not present on every object type."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectType: typing.List[ontologies_models.ObjectTypeApiName]
    missingInterfaceProperties: typing.List[ontologies_models.InterfacePropertyApiName]


@dataclass
class InterfacePropertiesNotFound(errors.NotFoundError):
    name: typing.Literal["InterfacePropertiesNotFound"]
    parameters: InterfacePropertiesNotFoundParameters
    error_instance_id: str


class InterfacePropertyNotFoundParameters(typing_extensions.TypedDict):
    """The requested interface property was not found on the interface type."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    interfaceType: ontologies_models.InterfaceTypeApiName
    interfaceProperty: ontologies_models.InterfacePropertyApiName


@dataclass
class InterfacePropertyNotFound(errors.NotFoundError):
    name: typing.Literal["InterfacePropertyNotFound"]
    parameters: InterfacePropertyNotFoundParameters
    error_instance_id: str


class InterfaceTypeNotFoundParameters(typing_extensions.TypedDict):
    """The requested interface type is not found, or the client token does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    apiName: typing_extensions.NotRequired[ontologies_models.InterfaceTypeApiName]
    rid: typing_extensions.NotRequired[ontologies_models.InterfaceTypeRid]


@dataclass
class InterfaceTypeNotFound(errors.NotFoundError):
    name: typing.Literal["InterfaceTypeNotFound"]
    parameters: InterfaceTypeNotFoundParameters
    error_instance_id: str


class InterfaceTypesNotFoundParameters(typing_extensions.TypedDict):
    """The requested interface types were not found, or the client token does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    apiName: typing.List[ontologies_models.InterfaceTypeApiName]
    rid: typing.List[ontologies_models.InterfaceTypeRid]


@dataclass
class InterfaceTypesNotFound(errors.NotFoundError):
    name: typing.Literal["InterfaceTypesNotFound"]
    parameters: InterfaceTypesNotFoundParameters
    error_instance_id: str


class InvalidAggregationOrderingParameters(typing_extensions.TypedDict):
    """Aggregation ordering can only be applied to metrics with exactly one groupBy clause."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class InvalidAggregationOrdering(errors.BadRequestError):
    name: typing.Literal["InvalidAggregationOrdering"]
    parameters: InvalidAggregationOrderingParameters
    error_instance_id: str


class InvalidAggregationOrderingWithNullValuesParameters(typing_extensions.TypedDict):
    """Aggregation ordering cannot be applied for groupBy clauses that allow null values."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class InvalidAggregationOrderingWithNullValues(errors.BadRequestError):
    name: typing.Literal["InvalidAggregationOrderingWithNullValues"]
    parameters: InvalidAggregationOrderingWithNullValuesParameters
    error_instance_id: str


class InvalidAggregationRangeParameters(typing_extensions.TypedDict):
    """Aggregation range should include one lt or lte and one gt or gte."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class InvalidAggregationRange(errors.BadRequestError):
    name: typing.Literal["InvalidAggregationRange"]
    parameters: InvalidAggregationRangeParameters
    error_instance_id: str


class InvalidAggregationRangePropertyTypeParameters(typing_extensions.TypedDict):
    """Range group by is not supported by property type."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    property: ontologies_models.PropertyApiName
    objectType: ontologies_models.ObjectTypeApiName
    propertyBaseType: ontologies_models.ValueType


@dataclass
class InvalidAggregationRangePropertyType(errors.BadRequestError):
    name: typing.Literal["InvalidAggregationRangePropertyType"]
    parameters: InvalidAggregationRangePropertyTypeParameters
    error_instance_id: str


class InvalidAggregationRangePropertyTypeForInterfaceParameters(typing_extensions.TypedDict):
    """Range group by is not supported by interface property type."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    interfaceProperty: ontologies_models.InterfacePropertyApiName
    interfaceType: ontologies_models.InterfaceTypeApiName
    propertyBaseType: ontologies_models.ValueType


@dataclass
class InvalidAggregationRangePropertyTypeForInterface(errors.BadRequestError):
    name: typing.Literal["InvalidAggregationRangePropertyTypeForInterface"]
    parameters: InvalidAggregationRangePropertyTypeForInterfaceParameters
    error_instance_id: str


class InvalidAggregationRangeValueParameters(typing_extensions.TypedDict):
    """Aggregation value does not conform to the expected underlying type."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    property: ontologies_models.PropertyApiName
    objectType: ontologies_models.ObjectTypeApiName
    propertyBaseType: ontologies_models.ValueType


@dataclass
class InvalidAggregationRangeValue(errors.BadRequestError):
    name: typing.Literal["InvalidAggregationRangeValue"]
    parameters: InvalidAggregationRangeValueParameters
    error_instance_id: str


class InvalidAggregationRangeValueForInterfaceParameters(typing_extensions.TypedDict):
    """Aggregation value does not conform to the expected underlying type."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    interfaceProperty: ontologies_models.InterfacePropertyApiName
    interfaceType: ontologies_models.InterfaceTypeApiName
    propertyBaseType: ontologies_models.ValueType


@dataclass
class InvalidAggregationRangeValueForInterface(errors.BadRequestError):
    name: typing.Literal["InvalidAggregationRangeValueForInterface"]
    parameters: InvalidAggregationRangeValueForInterfaceParameters
    error_instance_id: str


class InvalidApplyActionOptionCombinationParameters(typing_extensions.TypedDict):
    """The given options are individually valid but cannot be used in the given combination."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    invalidCombination: typing_extensions.NotRequired[ontologies_models.ApplyActionRequestOptions]


@dataclass
class InvalidApplyActionOptionCombination(errors.BadRequestError):
    name: typing.Literal["InvalidApplyActionOptionCombination"]
    parameters: InvalidApplyActionOptionCombinationParameters
    error_instance_id: str


class InvalidContentLengthParameters(typing_extensions.TypedDict):
    """A `Content-Length` header is required for all uploads, but was missing or invalid."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class InvalidContentLength(errors.BadRequestError):
    name: typing.Literal["InvalidContentLength"]
    parameters: InvalidContentLengthParameters
    error_instance_id: str


class InvalidContentTypeParameters(typing_extensions.TypedDict):
    """
    The `Content-Type` cannot be inferred from the request content and filename.
    Please check your request content and filename to ensure they are compatible.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class InvalidContentType(errors.BadRequestError):
    name: typing.Literal["InvalidContentType"]
    parameters: InvalidContentTypeParameters
    error_instance_id: str


class InvalidDerivedPropertyCollectionLimitParameters(typing_extensions.TypedDict):
    """
    The limit requested for a collectList or collectSet derived property is outside the supported range.
    Set limit to at least minLimit and no greater than maxLimit when maxLimit is provided.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    limit: int
    """The requested maximum number of values to collect."""

    maxLimit: typing_extensions.NotRequired[int]
    """
    The maximum supported number of values to collect, inclusive. Provided when limit exceeds the
    maximum; omitted when limit is below minLimit.
    """

    minLimit: int
    """The minimum supported number of values to collect, inclusive."""


@dataclass
class InvalidDerivedPropertyCollectionLimit(errors.BadRequestError):
    name: typing.Literal["InvalidDerivedPropertyCollectionLimit"]
    parameters: InvalidDerivedPropertyCollectionLimitParameters
    error_instance_id: str


class InvalidDerivedPropertyDefinitionParameters(typing_extensions.TypedDict):
    """Derived property definition was invalid due to shape of query or type checking."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectType: ontologies_models.ObjectTypeApiName
    derivedProperty: ontologies_models.DerivedPropertyApiName


@dataclass
class InvalidDerivedPropertyDefinition(errors.BadRequestError):
    name: typing.Literal["InvalidDerivedPropertyDefinition"]
    parameters: InvalidDerivedPropertyDefinitionParameters
    error_instance_id: str


class InvalidDerivedPropertyDefinitionOnInterfaceParameters(typing_extensions.TypedDict):
    """
    Derived property definition on an interface-typed object set was invalid due to shape of query or type
    checking.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    interfaceType: ontologies_models.InterfaceTypeApiName
    derivedProperty: ontologies_models.DerivedPropertyApiName


@dataclass
class InvalidDerivedPropertyDefinitionOnInterface(errors.BadRequestError):
    name: typing.Literal["InvalidDerivedPropertyDefinitionOnInterface"]
    parameters: InvalidDerivedPropertyDefinitionOnInterfaceParameters
    error_instance_id: str


class InvalidDurationGroupByPropertyTypeParameters(typing_extensions.TypedDict):
    """Invalid property type for duration groupBy."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    property: ontologies_models.PropertyApiName
    objectType: ontologies_models.ObjectTypeApiName
    propertyBaseType: ontologies_models.ValueType


@dataclass
class InvalidDurationGroupByPropertyType(errors.BadRequestError):
    name: typing.Literal["InvalidDurationGroupByPropertyType"]
    parameters: InvalidDurationGroupByPropertyTypeParameters
    error_instance_id: str


class InvalidDurationGroupByPropertyTypeForInterfaceParameters(typing_extensions.TypedDict):
    """Invalid interface property type for duration groupBy."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    interfaceProperty: ontologies_models.InterfacePropertyApiName
    interfaceType: ontologies_models.InterfaceTypeApiName
    propertyBaseType: ontologies_models.ValueType


@dataclass
class InvalidDurationGroupByPropertyTypeForInterface(errors.BadRequestError):
    name: typing.Literal["InvalidDurationGroupByPropertyTypeForInterface"]
    parameters: InvalidDurationGroupByPropertyTypeForInterfaceParameters
    error_instance_id: str


class InvalidDurationGroupByValueParameters(typing_extensions.TypedDict):
    """
    Duration groupBy value is invalid. Units larger than day must have value `1` and date properties do not support
    filtering on units smaller than day. As examples, neither bucketing by every two weeks nor bucketing a date by
    every two hours are allowed.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class InvalidDurationGroupByValue(errors.BadRequestError):
    name: typing.Literal["InvalidDurationGroupByValue"]
    parameters: InvalidDurationGroupByValueParameters
    error_instance_id: str


class InvalidFieldsParameters(typing_extensions.TypedDict):
    """
    The value of the given field does not match the expected pattern. For example, an Ontology object property `id`
    should be written `properties.id`.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    properties: typing.List[str]


@dataclass
class InvalidFields(errors.BadRequestError):
    name: typing.Literal["InvalidFields"]
    parameters: InvalidFieldsParameters
    error_instance_id: str


class InvalidGroupIdParameters(typing_extensions.TypedDict):
    """The provided value for a group id must be a UUID."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    groupId: str


@dataclass
class InvalidGroupId(errors.BadRequestError):
    name: typing.Literal["InvalidGroupId"]
    parameters: InvalidGroupIdParameters
    error_instance_id: str


class InvalidOrderTypeParameters(typing_extensions.TypedDict):
    """This query type does not support the provided order type"""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    orderType: typing_extensions.NotRequired[ontologies_models.SearchOrderByType]


@dataclass
class InvalidOrderType(errors.BadRequestError):
    name: typing.Literal["InvalidOrderType"]
    parameters: InvalidOrderTypeParameters
    error_instance_id: str


class InvalidParameterValueParameters(typing_extensions.TypedDict):
    """
    The value of the given parameter is invalid. See the documentation of `DataValue` for details on
    how parameters are represented.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    parameterBaseType: typing_extensions.NotRequired[ontologies_models.ValueType]
    parameterDataType: typing_extensions.NotRequired[ontologies_models.OntologyDataType]
    parameterId: ontologies_models.ParameterId
    parameterValue: typing_extensions.NotRequired[ontologies_models.DataValue]


@dataclass
class InvalidParameterValue(errors.BadRequestError):
    name: typing.Literal["InvalidParameterValue"]
    parameters: InvalidParameterValueParameters
    error_instance_id: str


class InvalidPropertyFilterValueParameters(typing_extensions.TypedDict):
    """
    The value of the given property filter is invalid. For instance, 2 is an invalid value for
    `isNull` in `properties.address.isNull=2` because the `isNull` filter expects a value of boolean type.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    expectedType: ontologies_models.ValueType
    propertyFilter: ontologies_models.PropertyFilter
    propertyFilterValue: ontologies_models.FilterValue
    property: ontologies_models.PropertyApiName


@dataclass
class InvalidPropertyFilterValue(errors.BadRequestError):
    name: typing.Literal["InvalidPropertyFilterValue"]
    parameters: InvalidPropertyFilterValueParameters
    error_instance_id: str


class InvalidPropertyFiltersCombinationParameters(typing_extensions.TypedDict):
    """The provided filters cannot be used together."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    propertyFilters: typing.List[ontologies_models.PropertyFilter]
    property: ontologies_models.PropertyApiName


@dataclass
class InvalidPropertyFiltersCombination(errors.BadRequestError):
    name: typing.Literal["InvalidPropertyFiltersCombination"]
    parameters: InvalidPropertyFiltersCombinationParameters
    error_instance_id: str


class InvalidPropertyTypeParameters(typing_extensions.TypedDict):
    """The given property type is not of the expected type."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    propertyBaseType: ontologies_models.ValueType
    property: ontologies_models.PropertyApiName


@dataclass
class InvalidPropertyType(errors.BadRequestError):
    name: typing.Literal["InvalidPropertyType"]
    parameters: InvalidPropertyTypeParameters
    error_instance_id: str


class InvalidPropertyValueParameters(typing_extensions.TypedDict):
    """
    The value of the given property is invalid. See the documentation of `PropertyValue` for details on
    how properties are represented.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    propertyBaseType: ontologies_models.ValueType
    property: ontologies_models.PropertyApiName
    propertyValue: ontologies_models.PropertyValue


@dataclass
class InvalidPropertyValue(errors.BadRequestError):
    name: typing.Literal["InvalidPropertyValue"]
    parameters: InvalidPropertyValueParameters
    error_instance_id: str


class InvalidQueryOutputValueParameters(typing_extensions.TypedDict):
    """
    The value of the query's output is invalid. This may be because the return value did not match the specified
    output type or constraints.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    outputDataType: ontologies_models.QueryDataType
    outputValue: typing_extensions.NotRequired[ontologies_models.DataValue]
    functionRid: ontologies_models.FunctionRid
    functionVersion: ontologies_models.FunctionVersion


@dataclass
class InvalidQueryOutputValue(errors.BadRequestError):
    name: typing.Literal["InvalidQueryOutputValue"]
    parameters: InvalidQueryOutputValueParameters
    error_instance_id: str


class InvalidQueryParameterValueParameters(typing_extensions.TypedDict):
    """
    The value of the given parameter is invalid. See the documentation of `DataValue` for details on
    how parameters are represented.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    parameterDataType: ontologies_models.QueryDataType
    parameterId: ontologies_models.ParameterId
    parameterValue: typing_extensions.NotRequired[ontologies_models.DataValue]


@dataclass
class InvalidQueryParameterValue(errors.BadRequestError):
    name: typing.Literal["InvalidQueryParameterValue"]
    parameters: InvalidQueryParameterValueParameters
    error_instance_id: str


class InvalidRangeQueryParameters(typing_extensions.TypedDict):
    """The specified query range filter is invalid."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    lt: typing_extensions.NotRequired[typing.Any]
    """Less than"""

    gt: typing_extensions.NotRequired[typing.Any]
    """Greater than"""

    lte: typing_extensions.NotRequired[typing.Any]
    """Less than or equal"""

    gte: typing_extensions.NotRequired[typing.Any]
    """Greater than or equal"""

    field: str


@dataclass
class InvalidRangeQuery(errors.BadRequestError):
    name: typing.Literal["InvalidRangeQuery"]
    parameters: InvalidRangeQueryParameters
    error_instance_id: str


class InvalidSortOrderParameters(typing_extensions.TypedDict):
    """
    The requested sort order of one or more properties is invalid. Valid sort orders are 'asc' or 'desc'. Sort
    order can also be omitted, and defaults to 'asc'.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    invalidSortOrder: str


@dataclass
class InvalidSortOrder(errors.BadRequestError):
    name: typing.Literal["InvalidSortOrder"]
    parameters: InvalidSortOrderParameters
    error_instance_id: str


class InvalidSortTypeParameters(typing_extensions.TypedDict):
    """The requested sort type of one or more clauses is invalid. Valid sort types are 'p' or 'properties'."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    invalidSortType: str


@dataclass
class InvalidSortType(errors.BadRequestError):
    name: typing.Literal["InvalidSortType"]
    parameters: InvalidSortTypeParameters
    error_instance_id: str


class InvalidTimeSeriesReferenceParameters(typing_extensions.TypedDict):
    """
    A time series reference edited by the Action failed validation. The `reason` indicates the specific
    failure: `ACCESS_DENIED` when the caller cannot access the referenced series or derived series
    template, `DATASOURCE_MISMATCH` when the reference does not belong to a time series sync backing the
    edited property, `INVALID_SERIES_ID_FORMAT` when a raw series ID is provided for a property that is
    not backed by exactly one time series sync, and `UNKNOWN` when the reason could not be determined.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    reason: ontologies_models.InvalidTimeSeriesReferenceReason


@dataclass
class InvalidTimeSeriesReference(errors.BadRequestError):
    name: typing.Literal["InvalidTimeSeriesReference"]
    parameters: InvalidTimeSeriesReferenceParameters
    error_instance_id: str


class InvalidTransactionEditPropertyValueParameters(typing_extensions.TypedDict):
    """
    The value of the given property is invalid. See the documentation of `DataValue` for details on
    how properties are represented for transaction edits.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    propertyApiName: ontologies_models.PropertyApiName
    propertyBaseType: ontologies_models.ValueType
    propertyValue: ontologies_models.DataValue


@dataclass
class InvalidTransactionEditPropertyValue(errors.BadRequestError):
    name: typing.Literal["InvalidTransactionEditPropertyValue"]
    parameters: InvalidTransactionEditPropertyValueParameters
    error_instance_id: str


class InvalidUserIdParameters(typing_extensions.TypedDict):
    """The provided value for a user id must be a UUID."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    userId: str


@dataclass
class InvalidUserId(errors.BadRequestError):
    name: typing.Literal["InvalidUserId"]
    parameters: InvalidUserIdParameters
    error_instance_id: str


class InvalidVectorDimensionParameters(typing_extensions.TypedDict):
    """The dimensions of the provided vector don't match the dimensions of the embedding model being queried."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    expectedSize: int
    providedSize: int


@dataclass
class InvalidVectorDimension(errors.BadRequestError):
    name: typing.Literal["InvalidVectorDimension"]
    parameters: InvalidVectorDimensionParameters
    error_instance_id: str


class LinkAlreadyExistsParameters(typing_extensions.TypedDict):
    """The link the user is attempting to create already exists."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class LinkAlreadyExists(errors.ConflictError):
    name: typing.Literal["LinkAlreadyExists"]
    parameters: LinkAlreadyExistsParameters
    error_instance_id: str


class LinkTypeNotFoundParameters(typing_extensions.TypedDict):
    """The link type is not found, or the user does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectType: typing_extensions.NotRequired[ontologies_models.ObjectTypeApiName]
    linkType: typing_extensions.NotRequired[ontologies_models.LinkTypeApiName]
    linkTypeId: typing_extensions.NotRequired[ontologies_models.LinkTypeId]


@dataclass
class LinkTypeNotFound(errors.NotFoundError):
    name: typing.Literal["LinkTypeNotFound"]
    parameters: LinkTypeNotFoundParameters
    error_instance_id: str


class LinkedObjectNotFoundParameters(typing_extensions.TypedDict):
    """The linked object with the given primary key is not found, or the user does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    linkType: ontologies_models.LinkTypeApiName
    linkedObjectType: ontologies_models.ObjectTypeApiName
    linkedObjectPrimaryKey: typing.Dict[
        ontologies_models.PropertyApiName, ontologies_models.PrimaryKeyValue
    ]


@dataclass
class LinkedObjectNotFound(errors.NotFoundError):
    name: typing.Literal["LinkedObjectNotFound"]
    parameters: LinkedObjectNotFoundParameters
    error_instance_id: str


class LoadObjectSetLinksNotSupportedParameters(typing_extensions.TypedDict):
    """Bulk loading object set links is not supported by Object Storage v1."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class LoadObjectSetLinksNotSupported(errors.InternalServerError):
    name: typing.Literal["LoadObjectSetLinksNotSupported"]
    parameters: LoadObjectSetLinksNotSupportedParameters
    error_instance_id: str


class MalformedPropertyFiltersParameters(typing_extensions.TypedDict):
    """At least one of requested filters are malformed. Please look at the documentation of `PropertyFilter`."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    malformedPropertyFilter: str


@dataclass
class MalformedPropertyFilters(errors.BadRequestError):
    name: typing.Literal["MalformedPropertyFilters"]
    parameters: MalformedPropertyFiltersParameters
    error_instance_id: str


class MarketplaceActionMappingNotFoundParameters(typing_extensions.TypedDict):
    """The given action could not be mapped to a Marketplace installation."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    actionType: ontologies_models.ActionTypeApiName
    artifactRepository: ontologies_models.ArtifactRepositoryRid
    packageName: ontologies_models.SdkPackageName


@dataclass
class MarketplaceActionMappingNotFound(errors.NotFoundError):
    name: typing.Literal["MarketplaceActionMappingNotFound"]
    parameters: MarketplaceActionMappingNotFoundParameters
    error_instance_id: str


class MarketplaceInstallationNotFoundParameters(typing_extensions.TypedDict):
    """The given marketplace installation could not be found or the user does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    artifactRepository: ontologies_models.ArtifactRepositoryRid
    packageName: ontologies_models.SdkPackageName


@dataclass
class MarketplaceInstallationNotFound(errors.NotFoundError):
    name: typing.Literal["MarketplaceInstallationNotFound"]
    parameters: MarketplaceInstallationNotFoundParameters
    error_instance_id: str


class MarketplaceLinkMappingNotFoundParameters(typing_extensions.TypedDict):
    """The given link could not be mapped to a Marketplace installation."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    linkType: ontologies_models.LinkTypeApiName
    artifactRepository: ontologies_models.ArtifactRepositoryRid
    packageName: ontologies_models.SdkPackageName


@dataclass
class MarketplaceLinkMappingNotFound(errors.NotFoundError):
    name: typing.Literal["MarketplaceLinkMappingNotFound"]
    parameters: MarketplaceLinkMappingNotFoundParameters
    error_instance_id: str


class MarketplaceObjectMappingNotFoundParameters(typing_extensions.TypedDict):
    """The given object could not be mapped to a Marketplace installation."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectType: ontologies_models.ObjectTypeApiName
    artifactRepository: ontologies_models.ArtifactRepositoryRid
    packageName: ontologies_models.SdkPackageName


@dataclass
class MarketplaceObjectMappingNotFound(errors.NotFoundError):
    name: typing.Literal["MarketplaceObjectMappingNotFound"]
    parameters: MarketplaceObjectMappingNotFoundParameters
    error_instance_id: str


class MarketplaceQueryMappingNotFoundParameters(typing_extensions.TypedDict):
    """The given query could not be mapped to a Marketplace installation."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    queryType: ontologies_models.QueryApiName
    artifactRepository: ontologies_models.ArtifactRepositoryRid
    packageName: ontologies_models.SdkPackageName


@dataclass
class MarketplaceQueryMappingNotFound(errors.NotFoundError):
    name: typing.Literal["MarketplaceQueryMappingNotFound"]
    parameters: MarketplaceQueryMappingNotFoundParameters
    error_instance_id: str


class MarketplaceSdkActionMappingNotFoundParameters(typing_extensions.TypedDict):
    """The given action could not be mapped to a Marketplace installation."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    actionType: ontologies_models.ActionTypeApiName
    sdkPackageRid: ontologies_models.SdkPackageRid
    sdkVersion: ontologies_models.SdkVersion


@dataclass
class MarketplaceSdkActionMappingNotFound(errors.NotFoundError):
    name: typing.Literal["MarketplaceSdkActionMappingNotFound"]
    parameters: MarketplaceSdkActionMappingNotFoundParameters
    error_instance_id: str


class MarketplaceSdkInstallationNotFoundParameters(typing_extensions.TypedDict):
    """The given marketplace installation could not be found or the user does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    sdkPackageRid: ontologies_models.SdkPackageRid
    sdkVersion: ontologies_models.SdkVersion


@dataclass
class MarketplaceSdkInstallationNotFound(errors.NotFoundError):
    name: typing.Literal["MarketplaceSdkInstallationNotFound"]
    parameters: MarketplaceSdkInstallationNotFoundParameters
    error_instance_id: str


class MarketplaceSdkLinkMappingNotFoundParameters(typing_extensions.TypedDict):
    """The given link could not be mapped to a Marketplace installation."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    linkType: ontologies_models.LinkTypeApiName
    sdkPackageRid: ontologies_models.SdkPackageRid
    sdkVersion: ontologies_models.SdkVersion


@dataclass
class MarketplaceSdkLinkMappingNotFound(errors.NotFoundError):
    name: typing.Literal["MarketplaceSdkLinkMappingNotFound"]
    parameters: MarketplaceSdkLinkMappingNotFoundParameters
    error_instance_id: str


class MarketplaceSdkObjectMappingNotFoundParameters(typing_extensions.TypedDict):
    """The given object could not be mapped to a Marketplace installation."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    localObjectType: typing_extensions.NotRequired[ontologies_models.ObjectTypeApiName]
    objectType: typing_extensions.NotRequired[ontologies_models.ObjectTypeRid]
    sdkPackageRid: ontologies_models.SdkPackageRid
    sdkVersion: ontologies_models.SdkVersion


@dataclass
class MarketplaceSdkObjectMappingNotFound(errors.NotFoundError):
    name: typing.Literal["MarketplaceSdkObjectMappingNotFound"]
    parameters: MarketplaceSdkObjectMappingNotFoundParameters
    error_instance_id: str


class MarketplaceSdkPropertyMappingNotFoundParameters(typing_extensions.TypedDict):
    """The given property could not be mapped to a Marketplace installation."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    propertyType: ontologies_models.PropertyApiName
    objectType: ontologies_models.ObjectTypeApiName
    sdkPackageRid: ontologies_models.SdkPackageRid
    sdkVersion: ontologies_models.SdkVersion


@dataclass
class MarketplaceSdkPropertyMappingNotFound(errors.NotFoundError):
    name: typing.Literal["MarketplaceSdkPropertyMappingNotFound"]
    parameters: MarketplaceSdkPropertyMappingNotFoundParameters
    error_instance_id: str


class MarketplaceSdkQueryMappingNotFoundParameters(typing_extensions.TypedDict):
    """The given query could not be mapped to a Marketplace installation."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    queryType: ontologies_models.QueryApiName
    sdkPackageRid: ontologies_models.SdkPackageRid
    sdkVersion: ontologies_models.SdkVersion


@dataclass
class MarketplaceSdkQueryMappingNotFound(errors.NotFoundError):
    name: typing.Literal["MarketplaceSdkQueryMappingNotFound"]
    parameters: MarketplaceSdkQueryMappingNotFoundParameters
    error_instance_id: str


class MediaItemAlreadyExistsParameters(typing_extensions.TypedDict):
    """
    A media item with the same identifier already exists in the destination media set, but read access was denied
    when the action tried to reuse it. This error does not confirm that a previous action succeeded.
    If a retry is needed, contact the Ontology administrator to resolve the conflict.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class MediaItemAlreadyExists(errors.ConflictError):
    name: typing.Literal["MediaItemAlreadyExists"]
    parameters: MediaItemAlreadyExistsParameters
    error_instance_id: str


class MediaUploadDestinationNotConfiguredParameters(typing_extensions.TypedDict):
    """
    The media reference property is backed by multiple media set views, and none of them are marked as the upload
    destination for this property. Set an upload destination on exactly one of the backing media set views for
    this property in Ontology Manager.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectType: ontologies_models.ObjectTypeApiName
    property: ontologies_models.PropertyApiName


@dataclass
class MediaUploadDestinationNotConfigured(errors.BadRequestError):
    name: typing.Literal["MediaUploadDestinationNotConfigured"]
    parameters: MediaUploadDestinationNotConfiguredParameters
    error_instance_id: str


class MediaUploadPropertyNotBackedByMediaSetViewParameters(typing_extensions.TypedDict):
    """
    The property is not backed by any media set view datasource and cannot accept media uploads. Add a media set
    view datasource that includes this property in Ontology Manager.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectType: ontologies_models.ObjectTypeApiName
    property: ontologies_models.PropertyApiName


@dataclass
class MediaUploadPropertyNotBackedByMediaSetView(errors.BadRequestError):
    name: typing.Literal["MediaUploadPropertyNotBackedByMediaSetView"]
    parameters: MediaUploadPropertyNotBackedByMediaSetViewParameters
    error_instance_id: str


class MissingParameterParameters(typing_extensions.TypedDict):
    """
    Required parameters are missing. Please look at the `parameters` field to see which required parameters are
    missing from the request.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    parameters: typing.List[ontologies_models.ParameterId]


@dataclass
class MissingParameter(errors.BadRequestError):
    name: typing.Literal["MissingParameter"]
    parameters: MissingParameterParameters
    error_instance_id: str


class MissingValueTypeReferenceParameters(typing_extensions.TypedDict):
    """This struct value type references another value type which either doesn't exist, or the user doesn't have access to."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    referencedRid: typing_extensions.NotRequired[ontologies_models.ValueTypeRid]
    rid: typing_extensions.NotRequired[ontologies_models.ValueTypeRid]


@dataclass
class MissingValueTypeReference(errors.BadRequestError):
    name: typing.Literal["MissingValueTypeReference"]
    parameters: MissingValueTypeReferenceParameters
    error_instance_id: str


class MultipleGroupByOnFieldNotSupportedParameters(typing_extensions.TypedDict):
    """Aggregation cannot group by on the same field multiple times."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    duplicateFields: typing.List[str]


@dataclass
class MultipleGroupByOnFieldNotSupported(errors.BadRequestError):
    name: typing.Literal["MultipleGroupByOnFieldNotSupported"]
    parameters: MultipleGroupByOnFieldNotSupportedParameters
    error_instance_id: str


class MultipleMediaUploadDestinationsParameters(typing_extensions.TypedDict):
    """
    The media reference property has multiple media set views marked as upload destinations. At most one media
    source per property should be configured as the upload destination. This typically indicates an inconsistent
    object type configuration; review the backing media sources for this property in Ontology Manager.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectType: ontologies_models.ObjectTypeApiName
    property: ontologies_models.PropertyApiName


@dataclass
class MultipleMediaUploadDestinations(errors.BadRequestError):
    name: typing.Literal["MultipleMediaUploadDestinations"]
    parameters: MultipleMediaUploadDestinationsParameters
    error_instance_id: str


class MultiplePropertyValuesNotSupportedParameters(typing_extensions.TypedDict):
    """
    One of the requested property filters does not support multiple values. Please include only a single value for
    it.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    propertyFilter: ontologies_models.PropertyFilter
    property: ontologies_models.PropertyApiName


@dataclass
class MultiplePropertyValuesNotSupported(errors.BadRequestError):
    name: typing.Literal["MultiplePropertyValuesNotSupported"]
    parameters: MultiplePropertyValuesNotSupportedParameters
    error_instance_id: str


class NotCipherFormattedParameters(typing_extensions.TypedDict):
    """
    The value intended for decryption with Cipher is not formatted correctly.
    It may already be a plaintext value and not require decryption.
    Ensure it is correctly formatted (CIPHER::<cipher-channel-rid>::<encrypted-value>::CIPHER).
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    value: str


@dataclass
class NotCipherFormatted(errors.BadRequestError):
    name: typing.Literal["NotCipherFormatted"]
    parameters: NotCipherFormattedParameters
    error_instance_id: str


class ObjectAlreadyExistsParameters(typing_extensions.TypedDict):
    """The object the user is attempting to create already exists."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class ObjectAlreadyExists(errors.ConflictError):
    name: typing.Literal["ObjectAlreadyExists"]
    parameters: ObjectAlreadyExistsParameters
    error_instance_id: str


class ObjectChangedParameters(typing_extensions.TypedDict):
    """An object used by this `Action` was changed by someone else while the `Action` was running."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    primaryKey: typing_extensions.NotRequired[ontologies_models.PropertyValue]
    objectType: typing_extensions.NotRequired[ontologies_models.ObjectTypeApiName]


@dataclass
class ObjectChanged(errors.ConflictError):
    name: typing.Literal["ObjectChanged"]
    parameters: ObjectChangedParameters
    error_instance_id: str


class ObjectEditMissingPrimaryKeyParameters(typing_extensions.TypedDict):
    """
    An add object edit in the transaction did not include the object's primary key property. The primary key
    property must be provided when creating an object.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectType: ontologies_models.ObjectTypeApiName
    primaryKey: ontologies_models.PropertyApiName


@dataclass
class ObjectEditMissingPrimaryKey(errors.BadRequestError):
    name: typing.Literal["ObjectEditMissingPrimaryKey"]
    parameters: ObjectEditMissingPrimaryKeyParameters
    error_instance_id: str


class ObjectNotFoundParameters(typing_extensions.TypedDict):
    """The requested object is not found, or the client token does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectType: typing_extensions.NotRequired[ontologies_models.ObjectTypeApiName]
    primaryKey: typing.Dict[ontologies_models.PropertyApiName, ontologies_models.PrimaryKeyValue]


@dataclass
class ObjectNotFound(errors.NotFoundError):
    name: typing.Literal["ObjectNotFound"]
    parameters: ObjectNotFoundParameters
    error_instance_id: str


class ObjectSetNotFoundParameters(typing_extensions.TypedDict):
    """The requested object set is not found, or the client token does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectSetRid: ontologies_models.ObjectSetRid


@dataclass
class ObjectSetNotFound(errors.NotFoundError):
    name: typing.Literal["ObjectSetNotFound"]
    parameters: ObjectSetNotFoundParameters
    error_instance_id: str


class ObjectTypeDatasourceChangedParameters(typing_extensions.TypedDict):
    """
    The action failed because a backing datasource of an edited object type was rebuilt during execution.

    Retrying the request may resolve this error. External write side effects may already have completed,
    even though the action failed. Only retry automatically if the action has no external write side
    effects or those effects are safe to repeat.

    If conflicts persist, consider running the action after datasource updates finish or reducing how
    often the datasource updates. Consider changing the action type to read committed isolation only
    if it meets the action's consistency requirements.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    functionRid: typing_extensions.NotRequired[ontologies_models.FunctionRid]
    functionVersion: typing_extensions.NotRequired[ontologies_models.FunctionVersion]
    objectTypeRid: typing_extensions.NotRequired[ontologies_models.ObjectTypeRid]


@dataclass
class ObjectTypeDatasourceChanged(errors.ConflictError):
    name: typing.Literal["ObjectTypeDatasourceChanged"]
    parameters: ObjectTypeDatasourceChangedParameters
    error_instance_id: str


class ObjectTypeDerivedPropertyNotSupportedParameters(typing_extensions.TypedDict):
    """
    The request uses an object type derived property in a way that is not supported. This occurs when results
    are sorted by the derived property, when the object set is filtered on the derived property, or when the
    derived property is returned only because the request asked for all properties of the object type (rather
    than naming it explicitly). To resolve this, remove the derived property from the sort ordering and from any
    filters, and select only the specific properties you need - you may select the derived property itself by
    name.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class ObjectTypeDerivedPropertyNotSupported(errors.BadRequestError):
    name: typing.Literal["ObjectTypeDerivedPropertyNotSupported"]
    parameters: ObjectTypeDerivedPropertyNotSupportedParameters
    error_instance_id: str


class ObjectTypeNotFoundParameters(typing_extensions.TypedDict):
    """The requested object type is not found, or the client token does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectType: typing_extensions.NotRequired[ontologies_models.ObjectTypeApiName]
    objectTypeRid: typing_extensions.NotRequired[ontologies_models.ObjectTypeRid]


@dataclass
class ObjectTypeNotFound(errors.NotFoundError):
    name: typing.Literal["ObjectTypeNotFound"]
    parameters: ObjectTypeNotFoundParameters
    error_instance_id: str


class ObjectTypeNotSyncedParameters(typing_extensions.TypedDict):
    """
    The requested object type is not synced into the ontology. Please reach out to your Ontology
    Administrator to re-index the object type in Ontology Management Application.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectType: ontologies_models.ObjectTypeApiName


@dataclass
class ObjectTypeNotSynced(errors.ConflictError):
    name: typing.Literal["ObjectTypeNotSynced"]
    parameters: ObjectTypeNotSyncedParameters
    error_instance_id: str


class ObjectTypesNotSyncedParameters(typing_extensions.TypedDict):
    """
    One or more of the requested object types are not synced into the ontology. Please reach out to your Ontology
    Administrator to re-index the object type(s) in Ontology Management Application.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectTypes: typing.List[ontologies_models.ObjectTypeApiName]


@dataclass
class ObjectTypesNotSynced(errors.ConflictError):
    name: typing.Literal["ObjectTypesNotSynced"]
    parameters: ObjectTypesNotSyncedParameters
    error_instance_id: str


class ObjectsExceededLimitParameters(typing_extensions.TypedDict):
    """
    There are more objects, but they cannot be returned by this API. Only 10,000 objects are available through this
    API for a given request.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class ObjectsExceededLimit(errors.BadRequestError):
    name: typing.Literal["ObjectsExceededLimit"]
    parameters: ObjectsExceededLimitParameters
    error_instance_id: str


class ObjectsModifiedConcurrentlyParameters(typing_extensions.TypedDict):
    """
    The provided objects are being modified concurrently and the operation would result in a conflict.
    The client should retry the request later.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    functionRid: typing_extensions.NotRequired[ontologies_models.FunctionRid]
    functionVersion: typing_extensions.NotRequired[ontologies_models.FunctionVersion]


@dataclass
class ObjectsModifiedConcurrently(errors.ConflictError):
    name: typing.Literal["ObjectsModifiedConcurrently"]
    parameters: ObjectsModifiedConcurrentlyParameters
    error_instance_id: str


class OntologyApiNameNotUniqueParameters(typing_extensions.TypedDict):
    """The given Ontology API name is not unique. Use the Ontology RID in place of the Ontology API name."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    ontologyApiName: ontologies_models.OntologyApiName


@dataclass
class OntologyApiNameNotUnique(errors.BadRequestError):
    name: typing.Literal["OntologyApiNameNotUnique"]
    parameters: OntologyApiNameNotUniqueParameters
    error_instance_id: str


class OntologyDefinitionOutOfSyncParameters(typing_extensions.TypedDict):
    """
    The ontology definition is temporarily out of sync. The indexed definition does not yet
    reflect the latest saved definition for this type. This is typically a transient condition that
    resolves as indexing completes.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectTypeRid: ontologies_models.ObjectTypeRid


@dataclass
class OntologyDefinitionOutOfSync(errors.ConflictError):
    name: typing.Literal["OntologyDefinitionOutOfSync"]
    parameters: OntologyDefinitionOutOfSyncParameters
    error_instance_id: str


class OntologyEditsExceededLimitParameters(typing_extensions.TypedDict):
    """
    The number of edits to the Ontology exceeded the allowed limit.
    This may happen because of the request or because the Action is modifying too many objects.
    Please change the size of your request or contact the Ontology administrator.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    editsCount: int
    editsLimit: int


@dataclass
class OntologyEditsExceededLimit(errors.BadRequestError):
    name: typing.Literal["OntologyEditsExceededLimit"]
    parameters: OntologyEditsExceededLimitParameters
    error_instance_id: str


class OntologyNotFoundParameters(typing_extensions.TypedDict):
    """The requested Ontology is not found, or the client token does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    ontologyRid: typing_extensions.NotRequired[ontologies_models.OntologyRid]
    apiName: typing_extensions.NotRequired[ontologies_models.OntologyApiName]


@dataclass
class OntologyNotFound(errors.NotFoundError):
    name: typing.Literal["OntologyNotFound"]
    parameters: OntologyNotFoundParameters
    error_instance_id: str


class OntologyScenarioNotFoundParameters(typing_extensions.TypedDict):
    """
    The requested scenario could not be found. It may not exist, may have expired, or the caller may not have
    permission to access it.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    scenarioRid: ontologies_models.OntologyScenarioRid


@dataclass
class OntologyScenarioNotFound(errors.NotFoundError):
    name: typing.Literal["OntologyScenarioNotFound"]
    parameters: OntologyScenarioNotFoundParameters
    error_instance_id: str


class OntologySyncingParameters(typing_extensions.TypedDict):
    """
    The requested object type has been changed in the **Ontology Manager** and changes are currently being applied. Wait a
    few seconds and try again.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectType: ontologies_models.ObjectTypeApiName


@dataclass
class OntologySyncing(errors.ConflictError):
    name: typing.Literal["OntologySyncing"]
    parameters: OntologySyncingParameters
    error_instance_id: str


class OntologySyncingObjectTypesParameters(typing_extensions.TypedDict):
    """
    One or more requested object types have been changed in the **Ontology Manager** and changes are currently being
    applied. Wait a few seconds and try again.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectTypes: typing.List[ontologies_models.ObjectTypeApiName]


@dataclass
class OntologySyncingObjectTypes(errors.ConflictError):
    name: typing.Literal["OntologySyncingObjectTypes"]
    parameters: OntologySyncingObjectTypesParameters
    error_instance_id: str


class ParameterObjectNotFoundParameters(typing_extensions.TypedDict):
    """The parameter object reference or parameter default value is not found, or the client token does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectType: ontologies_models.ObjectTypeApiName
    primaryKey: typing.Dict[ontologies_models.PropertyApiName, ontologies_models.PrimaryKeyValue]


@dataclass
class ParameterObjectNotFound(errors.NotFoundError):
    name: typing.Literal["ParameterObjectNotFound"]
    parameters: ParameterObjectNotFoundParameters
    error_instance_id: str


class ParameterObjectSetRidNotFoundParameters(typing_extensions.TypedDict):
    """The parameter object set RID is not found, or the client token does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectSetRid: core.RID


@dataclass
class ParameterObjectSetRidNotFound(errors.NotFoundError):
    name: typing.Literal["ParameterObjectSetRidNotFound"]
    parameters: ParameterObjectSetRidNotFoundParameters
    error_instance_id: str


class ParameterTypeNotSupportedParameters(typing_extensions.TypedDict):
    """
    The type of the requested parameter is not currently supported by this API. If you need support for this,
    please reach out to Palantir Support.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    parameterId: ontologies_models.ParameterId
    parameterBaseType: ontologies_models.ValueType


@dataclass
class ParameterTypeNotSupported(errors.BadRequestError):
    name: typing.Literal["ParameterTypeNotSupported"]
    parameters: ParameterTypeNotSupportedParameters
    error_instance_id: str


class ParametersNotFoundParameters(typing_extensions.TypedDict):
    """
    The provided parameter ID was not found for the action. Please look at the `configuredParameterIds` field
    to see which ones are available.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    actionType: ontologies_models.ActionTypeApiName
    unknownParameterIds: typing.List[ontologies_models.ParameterId]
    configuredParameterIds: typing.List[ontologies_models.ParameterId]


@dataclass
class ParametersNotFound(errors.BadRequestError):
    name: typing.Literal["ParametersNotFound"]
    parameters: ParametersNotFoundParameters
    error_instance_id: str


class ParentAttachmentPermissionDeniedParameters(typing_extensions.TypedDict):
    """The user does not have permission to parent attachments."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class ParentAttachmentPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ParentAttachmentPermissionDenied"]
    parameters: ParentAttachmentPermissionDeniedParameters
    error_instance_id: str


class PhoneticQueryNotSupportedParameters(typing_extensions.TypedDict):
    """The phonetic query is not supported."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class PhoneticQueryNotSupported(errors.BadRequestError):
    name: typing.Literal["PhoneticQueryNotSupported"]
    parameters: PhoneticQueryNotSupportedParameters
    error_instance_id: str


class PropertiesHaveDifferentIdsParameters(typing_extensions.TypedDict):
    """Properties used in ordering must have the same ids."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    properties: typing.List[ontologies_models.SharedPropertyTypeApiName]


@dataclass
class PropertiesHaveDifferentIds(errors.BadRequestError):
    name: typing.Literal["PropertiesHaveDifferentIds"]
    parameters: PropertiesHaveDifferentIdsParameters
    error_instance_id: str


class PropertiesNotFilterableParameters(typing_extensions.TypedDict):
    """
    Results could not be filtered by the requested properties. Please mark the properties as *Searchable* and
    *Selectable* in the **Ontology Manager** to be able to filter on those properties. There may be a short delay
    between the time a property is marked *Searchable* and *Selectable* and when it can be used.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    properties: typing.List[ontologies_models.PropertyApiName]


@dataclass
class PropertiesNotFilterable(errors.BadRequestError):
    name: typing.Literal["PropertiesNotFilterable"]
    parameters: PropertiesNotFilterableParameters
    error_instance_id: str


class PropertiesNotFoundParameters(typing_extensions.TypedDict):
    """The requested properties are not found on the object type."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectType: ontologies_models.ObjectTypeApiName
    properties: typing.List[ontologies_models.PropertyApiName]


@dataclass
class PropertiesNotFound(errors.NotFoundError):
    name: typing.Literal["PropertiesNotFound"]
    parameters: PropertiesNotFoundParameters
    error_instance_id: str


class PropertiesNotSearchableParameters(typing_extensions.TypedDict):
    """
    Search is not enabled on the specified properties. Please mark the properties as *Searchable*
    in the **Ontology Manager** to enable search on them. There may be a short delay
    between the time a property is marked *Searchable* and when it can be used.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    propertyApiNames: typing.List[ontologies_models.PropertyApiName]


@dataclass
class PropertiesNotSearchable(errors.BadRequestError):
    name: typing.Literal["PropertiesNotSearchable"]
    parameters: PropertiesNotSearchableParameters
    error_instance_id: str


class PropertiesNotSortableParameters(typing_extensions.TypedDict):
    """
    Results could not be ordered by the requested properties. Please mark the properties as *Searchable* and
    *Sortable* in the **Ontology Manager** to enable their use in `orderBy` parameters. There may be a short delay
    between the time a property is set to *Searchable* and *Sortable* and when it can be used.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    properties: typing.List[ontologies_models.PropertyApiName]


@dataclass
class PropertiesNotSortable(errors.BadRequestError):
    name: typing.Literal["PropertiesNotSortable"]
    parameters: PropertiesNotSortableParameters
    error_instance_id: str


class PropertyApiNameNotFoundParameters(typing_extensions.TypedDict):
    """
    A property that was required to have an API name, such as a primary key, is missing one. You can set an API
    name for it using the **Ontology Manager**.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    propertyId: ontologies_models.PropertyId
    propertyBaseType: ontologies_models.ValueType


@dataclass
class PropertyApiNameNotFound(errors.BadRequestError):
    name: typing.Literal["PropertyApiNameNotFound"]
    parameters: PropertyApiNameNotFoundParameters
    error_instance_id: str


class PropertyBaseTypeNotSupportedParameters(typing_extensions.TypedDict):
    """
    The type of the requested property is not currently supported by this API. If you need support for this,
    please reach out to Palantir Support.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectType: ontologies_models.ObjectTypeApiName
    property: ontologies_models.PropertyApiName
    propertyBaseType: ontologies_models.ValueType


@dataclass
class PropertyBaseTypeNotSupported(errors.BadRequestError):
    name: typing.Literal["PropertyBaseTypeNotSupported"]
    parameters: PropertyBaseTypeNotSupportedParameters
    error_instance_id: str


class PropertyExactMatchingNotSupportedParameters(typing_extensions.TypedDict):
    """A property that does not support exact matching is used in a setting that requires exact matching."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    propertyBaseType: ontologies_models.ValueType
    propertyTypeRid: typing_extensions.NotRequired[ontologies_models.PropertyTypeRid]


@dataclass
class PropertyExactMatchingNotSupported(errors.BadRequestError):
    name: typing.Literal["PropertyExactMatchingNotSupported"]
    parameters: PropertyExactMatchingNotSupportedParameters
    error_instance_id: str


class PropertyFiltersNotSupportedParameters(typing_extensions.TypedDict):
    """
    At least one of the requested property filters are not supported. See the documentation of `PropertyFilter` for
    a list of supported property filters.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    propertyFilters: typing.List[ontologies_models.PropertyFilter]
    property: ontologies_models.PropertyApiName


@dataclass
class PropertyFiltersNotSupported(errors.BadRequestError):
    name: typing.Literal["PropertyFiltersNotSupported"]
    parameters: PropertyFiltersNotSupportedParameters
    error_instance_id: str


class PropertyNotFoundParameters(typing_extensions.TypedDict):
    """Failed to find a provided property for a given object."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class PropertyNotFound(errors.BadRequestError):
    name: typing.Literal["PropertyNotFound"]
    parameters: PropertyNotFoundParameters
    error_instance_id: str


class PropertyNotFoundOnObjectParameters(typing_extensions.TypedDict):
    """Could not find the given property on the object. The user may not have permissions to see this property or it may be configured incorrectly."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectTypeRid: ontologies_models.ObjectTypeRid
    objectRid: ontologies_models.ObjectRid
    objectPropertyRid: ontologies_models.PropertyTypeRid


@dataclass
class PropertyNotFoundOnObject(errors.BadRequestError):
    name: typing.Literal["PropertyNotFoundOnObject"]
    parameters: PropertyNotFoundOnObjectParameters
    error_instance_id: str


class PropertyTypeDoesNotSupportNearestNeighborsParameters(typing_extensions.TypedDict):
    """The provided propertyIdentifier is not configured with an embedding model in the ontology."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class PropertyTypeDoesNotSupportNearestNeighbors(errors.BadRequestError):
    name: typing.Literal["PropertyTypeDoesNotSupportNearestNeighbors"]
    parameters: PropertyTypeDoesNotSupportNearestNeighborsParameters
    error_instance_id: str


class PropertyTypeNotFoundParameters(typing_extensions.TypedDict):
    """The requested property type is not found, or the client token does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectTypeApiName: typing_extensions.NotRequired[ontologies_models.ObjectTypeApiName]
    propertyApiName: typing_extensions.NotRequired[ontologies_models.PropertyApiName]


@dataclass
class PropertyTypeNotFound(errors.NotFoundError):
    name: typing.Literal["PropertyTypeNotFound"]
    parameters: PropertyTypeNotFoundParameters
    error_instance_id: str


class PropertyTypeRidNotFoundParameters(typing_extensions.TypedDict):
    """The requested property type RID is not found, or the client token does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    propertyTypeRid: typing_extensions.NotRequired[ontologies_models.PropertyTypeRid]


@dataclass
class PropertyTypeRidNotFound(errors.NotFoundError):
    name: typing.Literal["PropertyTypeRidNotFound"]
    parameters: PropertyTypeRidNotFoundParameters
    error_instance_id: str


class PropertyTypesSearchNotSupportedParameters(typing_extensions.TypedDict):
    """
    The search on the property types are not supported. See the `Search Objects` documentation for
    a list of supported search queries on different property types.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    parameters: typing.Dict[
        ontologies_models.PropertyFilter, typing.List[ontologies_models.PropertyApiName]
    ]


@dataclass
class PropertyTypesSearchNotSupported(errors.BadRequestError):
    name: typing.Literal["PropertyTypesSearchNotSupported"]
    parameters: PropertyTypesSearchNotSupportedParameters
    error_instance_id: str


class QueryDeploymentNotAvailableParameters(typing_extensions.TypedDict):
    """
    The query could not be executed because the deployment backing the function is not available. The function
    may have no deployment configured, the requested version may not be deployed, or the deployment may not be
    running. The owner of the function must deploy or start it before the query can be executed.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    functionRid: ontologies_models.FunctionRid
    functionVersion: ontologies_models.FunctionVersion


@dataclass
class QueryDeploymentNotAvailable(errors.InternalServerError):
    name: typing.Literal["QueryDeploymentNotAvailable"]
    parameters: QueryDeploymentNotAvailableParameters
    error_instance_id: str


class QueryEncounteredUserFacingErrorParameters(typing_extensions.TypedDict):
    """
    The authored `Query` failed to execute because of a user induced error. The message argument
    is meant to be displayed to the user.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    functionRid: ontologies_models.FunctionRid
    functionVersion: ontologies_models.FunctionVersion
    message: str


@dataclass
class QueryEncounteredUserFacingError(errors.ConflictError):
    name: typing.Literal["QueryEncounteredUserFacingError"]
    parameters: QueryEncounteredUserFacingErrorParameters
    error_instance_id: str


class QueryMemoryExceededLimitParameters(typing_extensions.TypedDict):
    """Memory limits were exceeded for the `Query` execution."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    functionRid: ontologies_models.FunctionRid
    functionVersion: ontologies_models.FunctionVersion


@dataclass
class QueryMemoryExceededLimit(errors.InternalServerError):
    name: typing.Literal["QueryMemoryExceededLimit"]
    parameters: QueryMemoryExceededLimitParameters
    error_instance_id: str


class QueryNotFoundParameters(typing_extensions.TypedDict):
    """The query is not found, or the user does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    query: ontologies_models.QueryApiName


@dataclass
class QueryNotFound(errors.NotFoundError):
    name: typing.Literal["QueryNotFound"]
    parameters: QueryNotFoundParameters
    error_instance_id: str


class QueryRuntimeErrorParameters(typing_extensions.TypedDict):
    """The authored `Query` failed to execute because of a runtime error."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    functionRid: ontologies_models.FunctionRid
    functionVersion: ontologies_models.FunctionVersion
    message: typing_extensions.NotRequired[str]
    stacktrace: typing_extensions.NotRequired[str]
    parameters: typing.Dict[ontologies_models.QueryRuntimeErrorParameter, str]


@dataclass
class QueryRuntimeError(errors.BadRequestError):
    name: typing.Literal["QueryRuntimeError"]
    parameters: QueryRuntimeErrorParameters
    error_instance_id: str


class QueryTimeExceededLimitParameters(typing_extensions.TypedDict):
    """Time limits were exceeded for the `Query` execution."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    functionRid: ontologies_models.FunctionRid
    functionVersion: ontologies_models.FunctionVersion


@dataclass
class QueryTimeExceededLimit(errors.BadRequestError):
    name: typing.Literal["QueryTimeExceededLimit"]
    parameters: QueryTimeExceededLimitParameters
    error_instance_id: str


class QueryVersionNotFoundParameters(typing_extensions.TypedDict):
    """The query could not be found at the provided version."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    apiName: ontologies_models.QueryApiName
    version: ontologies_models.FunctionVersion


@dataclass
class QueryVersionNotFound(errors.NotFoundError):
    name: typing.Literal["QueryVersionNotFound"]
    parameters: QueryVersionNotFoundParameters
    error_instance_id: str


class RateLimitReachedParameters(typing_extensions.TypedDict):
    """Unable to decrypt this CipherText because the available rate limits in Cipher licenses were reached."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    cipherChannel: core.RID


@dataclass
class RateLimitReached(errors.PermissionDeniedError):
    name: typing.Literal["RateLimitReached"]
    parameters: RateLimitReachedParameters
    error_instance_id: str


class ReturnValueTypeMismatchParameters(typing_extensions.TypedDict):
    """
    The value returned by the function backing the action does not match the action's declared return type. This
    can happen when the function is republished with a different output type. No edits were applied.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    functionRid: ontologies_models.FunctionRid
    functionVersion: ontologies_models.FunctionVersion
    expectedType: typing_extensions.NotRequired[str]
    actualType: typing_extensions.NotRequired[str]
    fieldName: typing_extensions.NotRequired[str]


@dataclass
class ReturnValueTypeMismatch(errors.BadRequestError):
    name: typing.Literal["ReturnValueTypeMismatch"]
    parameters: ReturnValueTypeMismatchParameters
    error_instance_id: str


class SharedPropertiesNotFoundParameters(typing_extensions.TypedDict):
    """The requested shared property types are not present on every object type."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectType: typing.List[ontologies_models.ObjectTypeApiName]
    missingSharedProperties: typing.List[ontologies_models.SharedPropertyTypeApiName]


@dataclass
class SharedPropertiesNotFound(errors.NotFoundError):
    name: typing.Literal["SharedPropertiesNotFound"]
    parameters: SharedPropertiesNotFoundParameters
    error_instance_id: str


class SharedPropertyTypeNotFoundParameters(typing_extensions.TypedDict):
    """The requested shared property type is not found, or the client token does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    apiName: typing_extensions.NotRequired[ontologies_models.SharedPropertyTypeApiName]
    rid: typing_extensions.NotRequired[ontologies_models.SharedPropertyTypeRid]


@dataclass
class SharedPropertyTypeNotFound(errors.NotFoundError):
    name: typing.Literal["SharedPropertyTypeNotFound"]
    parameters: SharedPropertyTypeNotFoundParameters
    error_instance_id: str


class SimilarityThresholdOutOfRangeParameters(typing_extensions.TypedDict):
    """The value of the similarity threshold must be in the range 0 &lt;= threshold &lt;= 1."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    providedThreshold: float


@dataclass
class SimilarityThresholdOutOfRange(errors.BadRequestError):
    name: typing.Literal["SimilarityThresholdOutOfRange"]
    parameters: SimilarityThresholdOutOfRangeParameters
    error_instance_id: str


class TimeSeriesNotFoundParameters(typing_extensions.TypedDict):
    """
    The requested time series was not found, or the client token does not have access to it.
    Check that the time series exists and that the client token has access to it.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class TimeSeriesNotFound(errors.NotFoundError):
    name: typing.Literal["TimeSeriesNotFound"]
    parameters: TimeSeriesNotFoundParameters
    error_instance_id: str


class TooManyNearestNeighborsRequestedParameters(typing_extensions.TypedDict):
    """The value of numNeighbors must be in the range 1 &lt;= numNeighbors &lt;= 500."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    requestedNumNeighbors: int
    maxNumNeighbors: int


@dataclass
class TooManyNearestNeighborsRequested(errors.BadRequestError):
    name: typing.Literal["TooManyNearestNeighborsRequested"]
    parameters: TooManyNearestNeighborsRequestedParameters
    error_instance_id: str


class UnauthorizedCipherOperationParameters(typing_extensions.TypedDict):
    """The provided token does not have permission to take a specific Cipher operation."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    cipherChannel: core.RID


@dataclass
class UnauthorizedCipherOperation(errors.PermissionDeniedError):
    name: typing.Literal["UnauthorizedCipherOperation"]
    parameters: UnauthorizedCipherOperationParameters
    error_instance_id: str


class UndecryptableValueParameters(typing_extensions.TypedDict):
    """
    The value intended for decryption with Cipher cannot be decrypted.
    Ensure it is correctly formatted (CIPHER::<cipher-channel-rid>:<encrypted-value>::CIPHER).
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    value: str


@dataclass
class UndecryptableValue(errors.BadRequestError):
    name: typing.Literal["UndecryptableValue"]
    parameters: UndecryptableValueParameters
    error_instance_id: str


class UnexpectedLinkTypeParameters(typing_extensions.TypedDict):
    """
    The operation does not support the cardinality of the supplied link type. Use one of the supported cardinalities
    listed in expectedLinkTypeCardinalities. If the list is empty, consult the operation's documentation for
    supported link type cardinalities.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    linkTypeCardinality: ontologies_models.LinkTypeCardinality
    expectedLinkTypeCardinalities: typing.List[ontologies_models.LinkTypeCardinality]
    """
    The link type cardinalities supported by the operation. May be empty; in that case, consult the
    operation's documentation for supported cardinalities.
    """


@dataclass
class UnexpectedLinkType(errors.BadRequestError):
    name: typing.Literal["UnexpectedLinkType"]
    parameters: UnexpectedLinkTypeParameters
    error_instance_id: str


class UniqueIdentifierLinkIdsDoNotExistInActionTypeParameters(typing_extensions.TypedDict):
    """
    One or more unique identifier link IDs specified in apply action overrides could not be found
    in the ActionType definition.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    unknownUniqueIdentifierLinkIds: typing.List[ontologies_models.UniqueIdentifierLinkId]


@dataclass
class UniqueIdentifierLinkIdsDoNotExistInActionType(errors.BadRequestError):
    name: typing.Literal["UniqueIdentifierLinkIdsDoNotExistInActionType"]
    parameters: UniqueIdentifierLinkIdsDoNotExistInActionTypeParameters
    error_instance_id: str


class UnknownParameterParameters(typing_extensions.TypedDict):
    """
    The provided parameters were not found. Please look at the `knownParameters` field
    to see which ones are available.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    unknownParameters: typing.List[ontologies_models.ParameterId]
    expectedParameters: typing.List[ontologies_models.ParameterId]


@dataclass
class UnknownParameter(errors.BadRequestError):
    name: typing.Literal["UnknownParameter"]
    parameters: UnknownParameterParameters
    error_instance_id: str


class UnsupportedActionReturnTypeParameters(typing_extensions.TypedDict):
    """
    The action type declares a return type, or a nested type, that is not supported by the API. The action has not
    been executed. Update the action type to use a supported return type before retrying.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    returnType: ontologies_models.QueryDataType


@dataclass
class UnsupportedActionReturnType(errors.BadRequestError):
    name: typing.Literal["UnsupportedActionReturnType"]
    parameters: UnsupportedActionReturnTypeParameters
    error_instance_id: str


class UnsupportedAnalyzerSelectionParameters(typing_extensions.TypedDict):
    """The queried properties do not support the selected analyzer."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    analyzerSelection: ontologies_models.AnalyzerSelection


@dataclass
class UnsupportedAnalyzerSelection(errors.BadRequestError):
    name: typing.Literal["UnsupportedAnalyzerSelection"]
    parameters: UnsupportedAnalyzerSelectionParameters
    error_instance_id: str


class UnsupportedFilterParameters(typing_extensions.TypedDict):
    """The query contains an unsupported filter."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    reason: str


@dataclass
class UnsupportedFilter(errors.BadRequestError):
    name: typing.Literal["UnsupportedFilter"]
    parameters: UnsupportedFilterParameters
    error_instance_id: str


class UnsupportedInterfaceBasedObjectSetParameters(typing_extensions.TypedDict):
    """Aggregations on interface-based object sets are not supported for object sets with OSv1 objects."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    interfaceType: ontologies_models.InterfaceTypeApiName


@dataclass
class UnsupportedInterfaceBasedObjectSet(errors.BadRequestError):
    name: typing.Literal["UnsupportedInterfaceBasedObjectSet"]
    parameters: UnsupportedInterfaceBasedObjectSetParameters
    error_instance_id: str


class UnsupportedObjectSetParameters(typing_extensions.TypedDict):
    """The requested object set is not supported."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class UnsupportedObjectSet(errors.BadRequestError):
    name: typing.Literal["UnsupportedObjectSet"]
    parameters: UnsupportedObjectSetParameters
    error_instance_id: str


class ValueTypeNotFoundParameters(typing_extensions.TypedDict):
    """The value type is not found, or the user does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    valueType: typing_extensions.NotRequired[ontologies_models.ValueTypeApiName]
    rid: typing_extensions.NotRequired[ontologies_models.ValueTypeRid]


@dataclass
class ValueTypeNotFound(errors.NotFoundError):
    name: typing.Literal["ValueTypeNotFound"]
    parameters: ValueTypeNotFoundParameters
    error_instance_id: str


class ViewObjectPermissionDeniedParameters(typing_extensions.TypedDict):
    """
    The provided token does not have permission to view any data sources backing this object type. Ensure the object
    type has backing data sources configured and visible.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    objectType: ontologies_models.ObjectTypeApiName


@dataclass
class ViewObjectPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ViewObjectPermissionDenied"]
    parameters: ViewObjectPermissionDeniedParameters
    error_instance_id: str


__all__ = [
    "ActionContainsDuplicateEdits",
    "ActionDidNotReturnValue",
    "ActionEditedPropertiesNotFound",
    "ActionEditsNotSupportedWithMarketplace",
    "ActionEditsReadOnlyEntity",
    "ActionNotFound",
    "ActionParameterInterfaceTypeNotFound",
    "ActionParameterObjectNotFound",
    "ActionParameterObjectTypeNotFound",
    "ActionTypeNotFound",
    "ActionValidationFailed",
    "AggregationAccuracyNotSupported",
    "AggregationDepthExceededLimit",
    "AggregationGroupCountExceededLimit",
    "AggregationMemoryExceededLimit",
    "AggregationMetricNotSupported",
    "AggregationMetricsNotFound",
    "AggregationNestedObjectSetSizeExceededLimit",
    "ApplyActionAlreadyCompleted",
    "ApplyActionAlreadyStarted",
    "ApplyActionFailed",
    "AttachmentNotFound",
    "AttachmentRidAlreadyExists",
    "AttachmentSizeExceededLimit",
    "BranchNotSupportedWithMarketplaceQuery",
    "CipherChannelNotFound",
    "CipherChannelNotResolvable",
    "CompositePrimaryKeyNotSupported",
    "ConsistentSnapshotError",
    "DefaultAndNullGroupsNotSupported",
    "DerivedPropertyApiNamesNotUnique",
    "DistinctEnumValuesExceededLimit",
    "DuplicateOrderBy",
    "EditObjectPermissionDenied",
    "FunctionEncounteredUserFacingError",
    "FunctionExecutionFailed",
    "FunctionExecutionTimedOut",
    "FunctionInvalidInput",
    "FunctionNotSupportedWithTransaction",
    "HighScaleComputationNotEnabled",
    "IncompatibleNestedObjectSet",
    "InterfaceBasedObjectSetNotSupported",
    "InterfaceLinkTypeNotFound",
    "InterfacePropertiesHaveDifferentIds",
    "InterfacePropertiesNotFound",
    "InterfacePropertyNotFound",
    "InterfaceTypeNotFound",
    "InterfaceTypesNotFound",
    "InvalidAggregationOrdering",
    "InvalidAggregationOrderingWithNullValues",
    "InvalidAggregationRange",
    "InvalidAggregationRangePropertyType",
    "InvalidAggregationRangePropertyTypeForInterface",
    "InvalidAggregationRangeValue",
    "InvalidAggregationRangeValueForInterface",
    "InvalidApplyActionOptionCombination",
    "InvalidContentLength",
    "InvalidContentType",
    "InvalidDerivedPropertyCollectionLimit",
    "InvalidDerivedPropertyDefinition",
    "InvalidDerivedPropertyDefinitionOnInterface",
    "InvalidDurationGroupByPropertyType",
    "InvalidDurationGroupByPropertyTypeForInterface",
    "InvalidDurationGroupByValue",
    "InvalidFields",
    "InvalidGroupId",
    "InvalidOrderType",
    "InvalidParameterValue",
    "InvalidPropertyFilterValue",
    "InvalidPropertyFiltersCombination",
    "InvalidPropertyType",
    "InvalidPropertyValue",
    "InvalidQueryOutputValue",
    "InvalidQueryParameterValue",
    "InvalidRangeQuery",
    "InvalidSortOrder",
    "InvalidSortType",
    "InvalidTimeSeriesReference",
    "InvalidTransactionEditPropertyValue",
    "InvalidUserId",
    "InvalidVectorDimension",
    "LinkAlreadyExists",
    "LinkTypeNotFound",
    "LinkedObjectNotFound",
    "LoadObjectSetLinksNotSupported",
    "MalformedPropertyFilters",
    "MarketplaceActionMappingNotFound",
    "MarketplaceInstallationNotFound",
    "MarketplaceLinkMappingNotFound",
    "MarketplaceObjectMappingNotFound",
    "MarketplaceQueryMappingNotFound",
    "MarketplaceSdkActionMappingNotFound",
    "MarketplaceSdkInstallationNotFound",
    "MarketplaceSdkLinkMappingNotFound",
    "MarketplaceSdkObjectMappingNotFound",
    "MarketplaceSdkPropertyMappingNotFound",
    "MarketplaceSdkQueryMappingNotFound",
    "MediaItemAlreadyExists",
    "MediaUploadDestinationNotConfigured",
    "MediaUploadPropertyNotBackedByMediaSetView",
    "MissingParameter",
    "MissingValueTypeReference",
    "MultipleGroupByOnFieldNotSupported",
    "MultipleMediaUploadDestinations",
    "MultiplePropertyValuesNotSupported",
    "NotCipherFormatted",
    "ObjectAlreadyExists",
    "ObjectChanged",
    "ObjectEditMissingPrimaryKey",
    "ObjectNotFound",
    "ObjectSetNotFound",
    "ObjectTypeDatasourceChanged",
    "ObjectTypeDerivedPropertyNotSupported",
    "ObjectTypeNotFound",
    "ObjectTypeNotSynced",
    "ObjectTypesNotSynced",
    "ObjectsExceededLimit",
    "ObjectsModifiedConcurrently",
    "OntologyApiNameNotUnique",
    "OntologyDefinitionOutOfSync",
    "OntologyEditsExceededLimit",
    "OntologyNotFound",
    "OntologyScenarioNotFound",
    "OntologySyncing",
    "OntologySyncingObjectTypes",
    "ParameterObjectNotFound",
    "ParameterObjectSetRidNotFound",
    "ParameterTypeNotSupported",
    "ParametersNotFound",
    "ParentAttachmentPermissionDenied",
    "PhoneticQueryNotSupported",
    "PropertiesHaveDifferentIds",
    "PropertiesNotFilterable",
    "PropertiesNotFound",
    "PropertiesNotSearchable",
    "PropertiesNotSortable",
    "PropertyApiNameNotFound",
    "PropertyBaseTypeNotSupported",
    "PropertyExactMatchingNotSupported",
    "PropertyFiltersNotSupported",
    "PropertyNotFound",
    "PropertyNotFoundOnObject",
    "PropertyTypeDoesNotSupportNearestNeighbors",
    "PropertyTypeNotFound",
    "PropertyTypeRidNotFound",
    "PropertyTypesSearchNotSupported",
    "QueryDeploymentNotAvailable",
    "QueryEncounteredUserFacingError",
    "QueryMemoryExceededLimit",
    "QueryNotFound",
    "QueryRuntimeError",
    "QueryTimeExceededLimit",
    "QueryVersionNotFound",
    "RateLimitReached",
    "ReturnValueTypeMismatch",
    "SharedPropertiesNotFound",
    "SharedPropertyTypeNotFound",
    "SimilarityThresholdOutOfRange",
    "TimeSeriesNotFound",
    "TooManyNearestNeighborsRequested",
    "UnauthorizedCipherOperation",
    "UndecryptableValue",
    "UnexpectedLinkType",
    "UniqueIdentifierLinkIdsDoNotExistInActionType",
    "UnknownParameter",
    "UnsupportedActionReturnType",
    "UnsupportedAnalyzerSelection",
    "UnsupportedFilter",
    "UnsupportedInterfaceBasedObjectSet",
    "UnsupportedObjectSet",
    "ValueTypeNotFound",
    "ViewObjectPermissionDenied",
]
