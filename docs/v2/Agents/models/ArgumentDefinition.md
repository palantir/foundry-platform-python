# ArgumentDefinition

The definition of a single argument.


## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**name** | ArgumentName | Yes |  |
**data_type** | DataType | Yes |  |
**is_optional** | Optional[bool] | No | Deprecated. Use `requirement` instead. Whether the argument is optional. If false or absent, the argument is required unless a default value is declared.  |
**requirement** | ArgumentRequirement | Yes | Whether the caller must provide this argument when starting an agent session.  |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
