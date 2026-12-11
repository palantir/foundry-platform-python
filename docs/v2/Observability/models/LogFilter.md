# LogFilter

A log-search filter. Supports a single field filter, negation, or a flat conjunction.


This is a discriminator type and does not contain any fields. Instead, it is a union
of of the models listed below.

This discriminator class uses the `type` field to differentiate between classes.

| Class | Value
| ------------ | -------------
SpanIdLogFilter | spanId
OriginTypeLogFilter | originType
NotLogFilter | not
FoundryTraceIdLogFilter | foundryTraceId
LogLineContainsLogFilter | logLineContains
LevelLogFilter | level
AndLogFilter | and
TraceOwningRidLogFilter | traceOwningRid
ResourceRidLogFilter | resourceRid


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
