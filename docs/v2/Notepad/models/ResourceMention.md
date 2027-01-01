# ResourceMention

An inline mention of a Foundry resource.

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**id** | Optional[ElementId] | No |  |
**resource_rid** | ResourceRid | Yes | The RID of the Foundry resource to mention. The resource is not validated when the document is created; mentions of resources that don't exist or that the reader can't access are still stored.  |
**formatting** | Optional[TextFormatting] | No | Text formatting for the mention. If omitted, the default formatting is used. |
**type** | Literal["resourceMention"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
