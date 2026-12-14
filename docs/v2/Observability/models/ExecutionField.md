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
- `branch` (string): `eq`, `in`, `isNull`. The Foundry branch, specified as either its RID or dataset
  branch identifier. Other branch names, including `main` and `master`, match the default branch.
  RIDs and dataset branch identifiers that cannot be found are rejected with `FoundryBranchNotFound`.
  `isNull` matches executions with no recorded branch. Omit this field to include executions from all
  branches.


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
| `"branch"` |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
