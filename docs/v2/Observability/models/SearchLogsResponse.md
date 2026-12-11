# SearchLogsResponse

A page of log search results.

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**data** | List[Log] | Yes | The log entries matching the query in the requested order. |
**next_page_token** | Optional[PageToken] | No |  |
**result_truncated** | bool | Yes | Whether additional matching logs were omitted because the search reached its result limit. |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
