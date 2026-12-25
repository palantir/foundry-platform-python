# ObjectCard

A block displaying an Ontology object and its properties.

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**id** | Optional[ElementId] | No |  |
**object** | ObjectReference | Yes |  |
**properties** | List[PropertyReference] | Yes | The properties to display, in order. If empty, a collection of default properties is displayed.  |
**type** | Literal["objectCard"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
