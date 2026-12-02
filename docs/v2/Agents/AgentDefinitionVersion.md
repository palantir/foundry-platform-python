# AgentDefinitionVersion

Method | HTTP request | Release Stage |
------------- | ------------- | ----- |
[**get**](#get) | **GET** /v2/agents/agentDefinitions/{agentDefinitionApiName}/versions/{agentDefinitionVersionVersion} | Public Beta |

# **get**
Get the AgentDefinitionVersion with the specified version.

### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**agent_definition_api_name** | AgentApiName |  |  |
**agent_definition_version_version** | AgentVersion |  |  |
**ontology** | OntologyIdentifier |  |  |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |

### Return type
**AgentDefinitionVersion**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# AgentApiName
agent_definition_api_name = None
# AgentVersion
agent_definition_version_version = None
# OntologyIdentifier
ontology = None
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None


try:
    api_response = client.agents.AgentDefinition.Version.get(
        agent_definition_api_name,
        agent_definition_version_version,
        ontology=ontology,
        preview=preview,
    )
    print("The get response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling Version.get: %s\n" % e)

```



### Authorization

Required scopes: [api:agents-read]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | AgentDefinitionVersion  |  | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

