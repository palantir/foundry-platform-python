# AgentSession

Method | HTTP request | Release Stage |
------------- | ------------- | ----- |
[**create**](#create) | **POST** /v2/agents/agentSessions | Public Beta |
[**get**](#get) | **GET** /v2/agents/agentSessions/{agentSessionId} | Public Beta |
[**get_session_state**](#get_session_state) | **GET** /v2/agents/agentSessions/{agentSessionId}/getSessionState | Public Beta |
[**send_event**](#send_event) | **POST** /v2/agents/agentSessions/{agentSessionId}/sendEvent | Public Beta |

# **create**
Create a session for the specified Agent version. Creating a session runs Agent logic and may modify
platform data.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**agent** | AgentIdentifier |  |  |
**agent_version** | AgentVersion | The Agent version the session was created for. |  |
**arguments** | Dict[ArgumentName, Optional[JsonValue]] | Values for the creation arguments.  A missing key is treated as as `undefined`. A present key with an empty value is treated as `null`.  |  |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |
**scenario_rid** | Optional[ScenarioRid] | The resource identifier of an ontology scenario to execute the Agent session in. If omitted, no explicit scenario is used.  | [optional] |

### Return type
**AgentSession**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# AgentIdentifier
agent = {
    "type": "agentApiName",
    "ontology": "customer-service",
    "agentApiName": "customerSupportAgent",
}
# AgentVersion | The Agent version the session was created for.
agent_version = "1.2.0"
# Dict[ArgumentName, Optional[JsonValue]] | Values for the creation arguments.  A missing key is treated as as `undefined`. A present key with an empty value is treated as `null`.
arguments = {"customer": {"name": "Alice"}}
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None
# Optional[ScenarioRid] | The resource identifier of an ontology scenario to execute the Agent session in. If omitted, no explicit scenario is used.
scenario_rid = "ri.actions..scenario.a1b2c3d4-e5f6-7890-abcd-ef1234567890"


try:
    api_response = client.agents.AgentSession.create(
        agent=agent,
        agent_version=agent_version,
        arguments=arguments,
        preview=preview,
        scenario_rid=scenario_rid,
    )
    print("The create response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling AgentSession.create: %s\n" % e)

```



### Authorization

Required scopes: [api:agents-write]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | AgentSession  | The created AgentSession | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

# **get**
Get the metadata of an Agent session.

### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**agent_session_id** | SessionId |  |  |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |

### Return type
**AgentSession**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# SessionId
agent_session_id = None
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None


try:
    api_response = client.agents.AgentSession.get(agent_session_id, preview=preview)
    print("The get response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling AgentSession.get: %s\n" % e)

```



### Authorization

Required scopes: [api:agents-read]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | AgentSession  |  | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

# **get_session_state**
Get the state of an Agent session.

### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**agent_session_id** | SessionId |  |  |
**consistency_key** | Optional[ConsistencyKey] | The minimum session state the response must include. If the requested state is not yet available, the result is `behind`. When omitted, the API returns the latest session state available to the server.  | [optional] |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |

### Return type
**GetStateResponse**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# SessionId
agent_session_id = None
# Optional[ConsistencyKey] | The minimum session state the response must include. If the requested state is not yet available, the result is `behind`. When omitted, the API returns the latest session state available to the server.
consistency_key = None
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None


try:
    api_response = client.agents.AgentSession.get_session_state(
        agent_session_id, consistency_key=consistency_key, preview=preview
    )
    print("The get_session_state response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling AgentSession.get_session_state: %s\n" % e)

```



### Authorization

Required scopes: [api:agents-read]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | GetStateResponse  |  | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

# **send_event**
Send an event to the specified Agent session. Handling an event runs Agent logic and may modify platform data. An
`accepted` result confirms that the event was accepted for handling. Retry a `sessionNotReady` result after a short delay.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**agent_session_id** | SessionId |  |  |
**event** | Event |  |  |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |

### Return type
**SendEventResponse**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# SessionId
agent_session_id = None
# Event
event = {
    "id": "b6d7e105-1793-47e9-a34b-72ecce7aef20",
    "eventType": "@platform/send-user-message",
    "payload": {"parts": [{"type": "text", "text": "Where is my order?"}]},
}
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None


try:
    api_response = client.agents.AgentSession.send_event(
        agent_session_id, event=event, preview=preview
    )
    print("The send_event response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling AgentSession.send_event: %s\n" % e)

```



### Authorization

Required scopes: [api:agents-write]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | SendEventResponse  |  | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

