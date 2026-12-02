# ExecutionField

The Execution property being filtered. Each field supports a specific set of operators:
- `status` (enum: SUCCEEDED, FAILED): `eq`, `in`
- `duration` (Core.Duration): `gte`, `lte`
- `userId` (Core.UserId): `eq`, `in`, `isNull`
- `callerRid` (string): `eq`, `in`, `isNull`
- `resourceVersion` (string): `eq`, `in`
- `failureReason` (string): `eq`, `in`
- `foundryTraceId` (string): `eq`, `in`
- `traceOwningRid` (string): `eq`, `in`


| **Value** |
| --------- |
| `"status"` |
| `"duration"` |
| `"userId"` |
| `"callerRid"` |
| `"resourceVersion"` |
| `"failureReason"` |
| `"foundryTraceId"` |
| `"traceOwningRid"` |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
