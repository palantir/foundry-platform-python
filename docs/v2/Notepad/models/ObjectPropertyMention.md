# ObjectPropertyMention

An inline mention displaying an Ontology object's property.

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**id** | Optional[ElementId] | No |  |
**custom_value_for_empty_property** | Optional[str] | No | The text to display in place of an empty property value. |
**disable_link** | Optional[bool] | No | If true, disables the link to Object Explorer from the object property. Defaults to false. |
**formatting** | Optional[TextFormatting] | No |  |
**hide_icon** | Optional[bool] | No | Whether to hide the object type icon. Defaults to false. |
**hide_popover** | Optional[bool] | No | Whether to hide the popover on hover. Defaults to true. |
**object** | ObjectReference | Yes |  |
**ontology_formatting** | Optional[ObjectPropertyMentionOntologyFormatting] | No |  |
**property** | PropertyReference | Yes | The property to display from the object. |
**show_property_name** | Optional[bool] | No | Whether to show the property name alongside the value. Defaults to false. |
**type** | Literal["objectPropertyMention"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
