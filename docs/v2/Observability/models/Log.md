# Log

Log

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**span_id** | LogSpanId | Yes | The OpenTelemetry-compliant span ID uniquely identifying this log entry within its trace. |
**resource_rid** | ResourceRid | Yes | The Resource Identifier (RID) of the resource that emitted this log. |
**level** | LogLevel | Yes | The severity level of the log entry. |
**time** | LogTime | Yes | The time at which the log was emitted. |
**message** | LogMessage | Yes | The log message. |
**foundry_trace_id** | LogFoundryTraceId | Yes | The Foundry trace ID associated with this log entry. Correlates with `Execution.foundryTraceId` for the same trace.  |
**trace_owning_rid** | ResourceRid | Yes | The RID of the resource that owns the trace context for this log entry. |
**content** | Optional[str] | No | The raw log payload, which may be a plain string or a structured JSON object containing additional attributes beyond the log message.  |
**resource_version** | LogResourceVersion | Yes | The version of the resource at the time the log was emitted. The format is determined by the resource type.  |
**user_id** | Optional[UserId] | No | The ID of the user whose action produced this log entry. |
**origin_type** | Optional[OriginType] | No | Type of origin that emitted this log line. |
**tags** | Dict[str, str] | Yes | Service-defined tags attached to this log entry. The `x-b3-traceId` is exposed here when present.  |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
