# ModelApi

The Model API is a specification that describes the inputs and outputs of a machine learning model. It is used to define the interface for the model, including the types of data that can be passed to it and the types of data that it will return.


## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**inputs** | List[ModelApiInput] | Yes |  |
**outputs** | List[ModelApiOutput] | Yes |  |
**adapter_runtime_configuration_schema** | Optional[Any] | No | The JSON Schema declared by the model adapter for its runtime configuration, including its defaults. Omitted when the adapter does not declare a schema.  |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
