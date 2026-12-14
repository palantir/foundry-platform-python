# ModelStudioCheckpoint

ModelStudioCheckpoint

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**rid** | ModelStudioCheckpointRid | Yes |  |
**created_time** | CreatedTime | Yes |  |
**expires_time** | Optional[datetime] | No | When the checkpoint expires. Absent if no expiration is scheduled. |
**progress_unit** | CheckpointProgressUnit | Yes |  |
**progress_value** | ModelStudioCheckpointProgressValue | Yes | Total epochs or optimizer steps completed, including progress before the run resumed. Compare values only when their `progressUnit` is the same. |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
