# SearchCommentsRequest

SearchCommentsRequest

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**resource_rid** | RID | Yes | The RID of the Foundry resource to retrieve comments for (objects, datasets, etc.). |
**sort_order** | Optional[SortOrder] | No | The order to sort comments. Defaults to NEWEST_TO_OLDEST. |
**page_size** | Optional[PageSize] | No | The number of comments to return per page. Defaults to 100, with a maximum of 1000.  |
**page_token** | Optional[PageToken] | No | Token for retrieving the next page of results from a previous request. |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
