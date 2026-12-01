# GteExecutionFilter

Matches executions where the specified field is greater than or equal to the value.
Only valid for ordered fields (currently `duration`).


## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**field** | ExecutionField | Yes |  |
**value** | Duration | Yes | The lower bound (inclusive). Supported units: MILLISECONDS, SECONDS, MINUTES, HOURS. Negative values are rejected.  |
**type** | Literal["gte"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
