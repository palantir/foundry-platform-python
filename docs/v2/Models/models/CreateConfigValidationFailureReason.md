# CreateConfigValidationFailureReason

A specific reason why configuration validation failed.

This is a discriminator type and does not contain any fields. Instead, it is a union
of of the models listed below.

This discriminator class uses the `type` field to differentiate between classes.

| Class | Value
| ------------ | -------------
JsonSchemaValidationError | jsonSchemaValidationFailure
OutputResourceInDifferentProjectError | outputResourceInDifferentProject
OtherValidationError | other
UnsupportedFunctionInputError | unsupportedFunctionInput
MissingWorkerConfigOutputError | missingWorkerConfigOutput
MissingRequiredDatasetColumnError | missingRequiredDatasetColumn
MultiplePropertiesNotAllowedForTrainerError | multiplePropertiesNotAllowedForTrainer
UnsupportedAgentFunctionArtifactError | unsupportedAgentFunctionArtifact
FieldValidationError | fieldValidationFailure
UnsupportedModelInputSourceError | unsupportedModelInputSource
UnknownColumnSpecIdInConfigColumnMappingError | unknownColumnSpecIdInConfigColumnMapping
NoCommittedTransactionsForDatasetError | noCommittedTransactionsForDataset
InvalidWorkerConfigInputTypeError | invalidWorkerConfigInputType
AgentFunctionNotFoundError | agentFunctionNotFound
AgentInputNotFoundError | agentInputNotFound
ModelInputAlsoOutputError | modelInputAlsoOutput
AgentNotBackedByDurableFunctionError | agentNotBackedByDurableFunction
FunctionInputNotFoundError | functionInputNotFound
ModelInputVersionNotFoundError | modelInputVersionNotFound
UnsupportedDatasetFieldTypeError | unsupportedDatasetFieldType
AgentFunctionNotTypeScriptV2Error | agentFunctionNotTypeScriptV2
ChangelogTooLongError | changelogTooLong
MultipleColumnsNotAllowedForTrainerError | multipleColumnsNotAllowedForTrainer
MissingWorkerConfigInputDatasetColumnMappingError | missingWorkerConfigInputDatasetColumnMapping
DatasetSchemaNotFoundError | datasetSchemaNotFound
MissingWorkerConfigInputError | missingWorkerConfigInput
MissingWorkerConfigInputObjectSetPropertyMappingError | missingWorkerConfigInputObjectSetPropertyMapping
OutputResourceNotFoundError | outputResourceNotFound
InvalidResourceConfigurationError | invalidResourceConfiguration


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
