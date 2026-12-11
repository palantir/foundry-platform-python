# ResourceLogSearchScope

ResourceLogSearchScope

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**resource_rids** | List[ResourceRid] | Yes | Resources to include in the search scope. Must not be empty. |
**strategy** | Optional[ResourceScopeStrategy] | No | Defaults to `ANY_RELATED`. |
**type** | Literal["resources"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
