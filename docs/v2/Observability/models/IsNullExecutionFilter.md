# IsNullExecutionFilter

Matches executions where the specified field is absent. Only valid for optional fields
(e.g., `callerRid` for "no caller", `userId` for system-triggered executions).


## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**field** | ExecutionField | Yes |  |
**type** | Literal["isNull"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
