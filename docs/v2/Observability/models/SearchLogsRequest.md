# SearchLogsRequest

SearchLogsRequest

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**trace_owning_rid** | ResourceRid | Yes | The RID of the resource that owns the trace context to search within. |
**start_time** | Optional[datetime] | No | Return log entries emitted at or after this time. Defaults to 24 hours ago. |
**end_time** | Optional[datetime] | No | Return log entries emitted before this time (exclusive). Defaults to now. |
**where** | Optional[LogFilter] | No | Optional filter to narrow the log search results. Supports filtering by log level, resource, log line content, and boolean combinations (and/or/not).  |
**page_size** | Optional[PageSize] | No | The maximum number of log entries to return per page. Maximum value is 100.  |
**page_token** | Optional[PageToken] | No | A token to retrieve the next page of results from a previous request.  |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
