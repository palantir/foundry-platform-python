# SessionStateAvailable

The requested state and its session status are available.

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**arguments** | Dict[ArgumentName, Optional[JsonValue]] | Yes | The original session arguments, structured according to the selected Agent version.  A present key with an empty value is treated as `null`.  |
**consistency_key** | ConsistencyKey | Yes | Identifies the latest session state reflected by this response. |
**agent_state** | AgentState | Yes |  |
**context_items** | Dict[ContextItemId, ContextItem] | Yes | Every context item known to the session, keyed by its identifier. |
**context_item_order** | List[ContextItemId] | Yes | The top-level order of context items. |
**status** | SessionStatus | Yes |  |
**type** | Literal["available"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
