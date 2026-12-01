# ListExecutionsResourceRequest

ListExecutionsResourceRequest

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**start_time** | Optional[datetime] | No | Return executions that started at or after this time. Defaults to 24 hours ago. |
**end_time** | Optional[datetime] | No | Return executions that started before this time (exclusive). Defaults to now. |
**where** | Optional[ExecutionFilter] | No | Optional filter to narrow the execution results. |
**page_size** | Optional[PageSize] | No | The maximum number of executions to return per page. Maximum value is 100.  |
**page_token** | Optional[PageToken] | No | A token to retrieve the next page of results from a previous request.  |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
