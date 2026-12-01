# Event

An event sent to an Agent session.

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**id** | EventId | Yes |  |
**event_type** | EventType | Yes | Discriminator value that the Agent uses to select an event handler. |
**payload** | Optional[JsonValue] | No | The expected shape of this value is defined in eventDefinitions on the AgentDefinitionVersion. An empty value is treated as `null`.  |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
