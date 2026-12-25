# Placeholder

A stand-in for an element that this API cannot represent or that could not be loaded.


## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**id** | Optional[ElementId] | No | The ID of the element this placeholder stands in for. May be absent in some cases.  |
**element_type** | str | Yes | The type of element this placeholder stands in for, such as "ObjectCard", or "Unknown" if the type cannot be determined.  |
**reason** | str | Yes | A human-readable explanation of why a placeholder was returned. The wording may change, so clients should not parse it.  |
**type** | Literal["placeholder"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
