# SendEventAccepted

The event was accepted for asynchronous handling.

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**consistency_key** | ConsistencyKey | Yes | The consistency key for the accepted event. Can be passed to the `getSessionState` endpoint to ensure that the returned state includes the result of handling the event.  |
**type** | Literal["accepted"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
