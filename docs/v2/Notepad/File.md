# File

Method | HTTP request | Release Stage |
------------- | ------------- | ----- |
[**content**](#content) | **GET** /v2/notepad/files/{fileRid}/content | Stable |

# **content**
Download file content.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**file_rid** | FileRid |  |  |

### Return type
**bytes**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# FileRid
file_rid = None


try:
    api_response = client.notepad.File.content(file_rid)
    print("The content response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling File.content: %s\n" % e)

```



### Authorization

Required scopes: [api:notepad-export]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | bytes  |  | application/octet-stream |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

