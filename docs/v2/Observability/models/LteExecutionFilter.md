# LteExecutionFilter

Matches executions where the specified field is less than or equal to the value.
Only valid for ordered fields (currently `duration`).


## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**field** | ExecutionField | Yes |  |
**value** | Duration | Yes | The upper bound (inclusive). Supported units: MILLISECONDS, SECONDS, MINUTES, HOURS. Negative values are rejected.  |
**type** | Literal["lte"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
