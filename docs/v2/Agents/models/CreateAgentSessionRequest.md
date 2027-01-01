# CreateAgentSessionRequest

CreateAgentSessionRequest

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**agent** | AgentIdentifier | Yes |  |
**arguments** | Dict[ArgumentName, Optional[JsonValue]] | Yes | Values for the creation arguments.  A missing key is treated as as `undefined`. A present key with an empty value is treated as `null`.  |
**scenario_rid** | Optional[ScenarioRid] | No | The resource identifier of an ontology scenario to execute the Agent session in. If omitted, no explicit scenario is used.  |
**agent_version** | AgentVersion | Yes | The Agent version the session was created for. |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
