# SpanIdLogFilter

Matches logs from up to 100 spans within one Foundry trace.

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**foundry_trace_id** | str | Yes |  |
**span_ids** | List[str] | Yes | Non-empty list of 16-character lowercase hexadecimal span IDs. |
**type** | Literal["spanId"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
