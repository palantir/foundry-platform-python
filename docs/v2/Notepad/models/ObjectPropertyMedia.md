# ObjectPropertyMedia

A block displaying media from an Ontology object's property.

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**id** | Optional[ElementId] | No |  |
**export_config** | Optional[ObjectPropertyMediaExportConfig] | No |  |
**object** | ObjectReference | Yes |  |
**property** | PropertyReference | Yes |  |
**size** | Optional[BlockSize] | No | Several image media types support resizing. For other media types, this field may be ignored or cleared.  |
**type** | Literal["objectPropertyMedia"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
