# Log

Log

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**log_id** | LogId | Yes | The stable identifier of this log entry. |
**span_id** | LogSpanId | Yes | The OpenTelemetry-compliant span ID associated with this log entry. |
**resource_rid** | ResourceRid | Yes | The RID of the resource that emitted this log. |
**level** | LogLevel | Yes | The severity level of the log entry. |
**time** | LogTime | Yes | The time at which the log was emitted. |
**message** | LogMessage | Yes | The log message. |
**foundry_trace_id** | LogFoundryTraceId | Yes | The Foundry trace ID associated with this log entry. |
**trace_owning_rid** | ResourceRid | Yes | The RID of the resource that owns the trace context for this log entry. |
**content** | Optional[Any] | No | The raw log payload, which may be plain text or structured JSON. |
**resource_version** | LogResourceVersion | Yes | The version of the producing resource when the log was emitted. |
**user_id** | Optional[UserId] | No | The ID of the user whose action produced this log entry. |
**origin_type** | Optional[OriginType] | No | Type of origin that emitted this log line. |
**tags** | Dict[str, str] | Yes | Service-defined tags attached to this log entry. |
**service_name** | LogServiceName | Yes | The name of the service that emitted the log. |
**resource_branch_rid** | Optional[ResourceRid] | No | The global branch RID of the resource that emitted the log. |
**scenario_rid** | Optional[ResourceRid] | No | The scenario associated with the execution that emitted the log. |
**parameters** | Dict[str, Any] | Yes | Service-defined parameters attached to this log entry. |
**log_group_id** | Optional[str] | No | A stable activity identifier shared by related logs when available. |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
