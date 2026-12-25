# AgentSession

AgentSession

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**id** | SessionId | Yes |  |
**agent_rid** | AgentRid | Yes | The Agent the session was created for. |
**agent_api_name_identifier** | Optional[AgentApiNameIdentifier] | No | The Agent API name and ontology RID for the Agent the session was created for. Empty if the Agent does not have an ontology binding.  |
**agent_version** | AgentVersion | Yes | The Agent version the session was created for. |
**metadata** | SessionMetadata | Yes | Additional metadata for the Agent session. |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
