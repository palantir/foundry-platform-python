# Template

Method | HTTP request | Release Stage |
------------- | ------------- | ----- |
[**generate**](#generate) | **POST** /v2/notepad/templates/{templateRid}/generate | Stable |

# **generate**
Creates a new GenerationJob. The template generation job will produce new document content by applying 
template parameters to an existing template. If the GenerationJob succeeds, the resulting contents can
be saved as a new Document or exported to a File.

The user must have the api:notepad-write scope to create GenerationJobs. Once created a GenerationJob
is only accessible to the user that created it.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**template_rid** | TemplateRid |  |  |
**template_parameters** | Dict[TemplateParameterName, TemplateParameterValue] | The parameters to apply to the template during generation.  |  |
**template_version** | Optional[TemplateVersion] | The published version of the template to use. If not provided, the latest published version will be used.  | [optional] |

### Return type
**GenerationJobRid**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# TemplateRid
template_rid = None
# Dict[TemplateParameterName, TemplateParameterValue] | The parameters to apply to the template during generation.
template_parameters = {"customerName": {"type": "string", "value": "John Doe"}}
# Optional[TemplateVersion] | The published version of the template to use. If not provided, the latest published version will be used.
template_version = 42


try:
    api_response = client.notepad.Template.generate(
        template_rid, template_parameters=template_parameters, template_version=template_version
    )
    print("The generate response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling Template.generate: %s\n" % e)

```



### Authorization

Required scopes: [api:notepad-write]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | GenerationJobRid  |  | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

