# Execution

A single run of a Foundry compute resource (e.g., one function invocation,
one automation run).


## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**trace_owning_rid** | ResourceRid | Yes | The RID of the resource that owns the trace context for this execution. Pair with `foundryTraceId` to retrieve logs for the execution.  |
**foundry_trace_id** | str | Yes | The Foundry trace ID for this execution. Uniquely identifies the trace, but on its own is not yet sufficient to look up logs — pair with `traceOwningRid` to retrieve logs for the execution.  |
**resource_rid** | ResourceRid | Yes | The Resource Identifier (RID) of the resource that produced this execution. |
**resource_version** | str | Yes | The version of the resource at the time of execution. |
**status** | ExecutionStatus | Yes | Whether the execution succeeded or failed. |
**failure_reason** | Optional[str] | No | An enumerated reason for why the execution failed, if applicable. This is a classification string (e.g., "invalid_parameter", "timeout"), not free-text.  |
**start_time** | datetime | Yes | The time at which the execution started. |
**duration** | Duration | Yes | The total duration of the execution. |
**caller_rid** | Optional[str] | No | The RID of the caller that triggered the execution (e.g., the Workshop app or automation that initiated it).  |
**user_id** | Optional[UserId] | No | The ID of the user whose action produced this execution. |
**branch** | Optional[ExecutionBranch] | No | The branch the execution ran on. Empty if the execution has no recorded branch. |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
