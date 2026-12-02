# GenerationJob

Method | HTTP request | Release Stage |
------------- | ------------- | ----- |
[**get**](#get) | **GET** /v2/notepad/templates/{templateRid}/generationJobs/{generationJobRid} | Stable |
[**save_document**](#save_document) | **POST** /v2/notepad/templates/{templateRid}/generationJobs/{generationJobRid}/saveDocument | Stable |

# **get**
Load an existing GenerationJob. This is used to monitor job progress.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**template_rid** | TemplateRid |  |  |
**generation_job_rid** | GenerationJobRid |  |  |

### Return type
**GenerationJob**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# TemplateRid
template_rid = None
# GenerationJobRid
generation_job_rid = None


try:
    api_response = client.notepad.Template.GenerationJob.get(template_rid, generation_job_rid)
    print("The get response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling GenerationJob.get: %s\n" % e)

```



### Authorization

Required scopes: [api:notepad-write]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | GenerationJob  |  | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

# **save_document**
Save generated content as a new notepad document. This is only possible if the GenerationJob succeeded.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**template_rid** | TemplateRid |  |  |
**generation_job_rid** | GenerationJobRid |  |  |
**parent_folder_rid** | FolderRid | The parent folder to save the document in.  |  |
**document_name** | Optional[str] | The name of the document to save. If not provided, a name will be generated.  | [optional] |

### Return type
**SaveDocumentResponse**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# TemplateRid
template_rid = None
# GenerationJobRid
generation_job_rid = None
# FolderRid | The parent folder to save the document in.
parent_folder_rid = "ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791"
# Optional[str] | The name of the document to save. If not provided, a name will be generated.
document_name = None


try:
    api_response = client.notepad.Template.GenerationJob.save_document(
        template_rid,
        generation_job_rid,
        parent_folder_rid=parent_folder_rid,
        document_name=document_name,
    )
    print("The save_document response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling GenerationJob.save_document: %s\n" % e)

```



### Authorization

Required scopes: [api:notepad-write]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | SaveDocumentResponse  |  | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

