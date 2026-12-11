# SearchLogsRequest

SearchLogsRequest

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**scope** | LogSearchScope | Yes | Non-empty resource or project scope to search. |
**start_time** | Optional[datetime] | No | Return log entries emitted at or after this time. Defaults to 24 hours before `endTime`.  |
**end_time** | Optional[datetime] | No | Return log entries emitted before this time (exclusive). Defaults to now. |
**where** | Optional[LogFilter] | No | Optional filter to narrow results. Use `and` to require multiple clauses.  |
**sort_order** | Optional[LogSortOrder] | No | Sort order for matching logs. Defaults to `TIME_DESC`. |
**page_size** | Optional[PageSize] | No | The maximum number of log entries to return per page. Defaults to 25 and cannot exceed 25.  |
**page_token** | Optional[PageToken] | No | A token to retrieve the next page of results from a previous request.  |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
