# Document

Method | HTTP request | Release Stage |
------------- | ------------- | ----- |
[**create**](#create) | **POST** /v2/notepad/documents | Private Beta |
[**get**](#get) | **GET** /v2/notepad/documents/{documentRid}/get | Private Beta |

# **create**
Creates a Document in the specified parent folder, optionally with a name and content.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**parent_folder_rid** | FolderRid | The parent folder to create the Document in. |  |
**content** | Optional[DocumentContent] | The content of the Document. If omitted, the Document is created empty. | [optional] |
**document_name** | Optional[str] | The name of the Document. If not provided, a name will be generated. | [optional] |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |

### Return type
**Document**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# FolderRid | The parent folder to create the Document in.
parent_folder_rid = "ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791"
# Optional[DocumentContent] | The content of the Document. If omitted, the Document is created empty.
content = {
    "children": [
        {
            "type": "text",
            "textBlockType": "HEADING_ONE",
            "inlines": [{"type": "text", "text": "Quarterly Report"}],
        },
        {
            "type": "text",
            "textBlockType": "PARAGRAPH",
            "alignment": "LEFT",
            "inlines": [{"type": "text", "text": "Revenue grew 12% this quarter."}],
        },
    ]
}
# Optional[str] | The name of the Document. If not provided, a name will be generated.
document_name = None
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None


try:
    api_response = client.notepad.Document.create(
        parent_folder_rid=parent_folder_rid,
        content=content,
        document_name=document_name,
        preview=preview,
    )
    print("The create response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling Document.create: %s\n" % e)

```



### Authorization

Required scopes: [api:notepad-write]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | Document  | The created Document | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

# **get**
Loads the contents of a Document.

Elements that this API cannot represent, that cannot be loaded, or that the caller does not have access
to are returned as "placeholder" elements. Requests made with scoped tokens may return additional
placeholders.

Clients should be aware that new Block or Inline subtypes may be added to this endpoint in the future,
and some elements that are currently returned as placeholders will instead be returned as those new
subtypes.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**document_rid** | DocumentRid |  |  |
**include_load_token** | Optional[bool] | Whether to include a load token in the response. Only request a load token if you intend to edit the Document afterwards. Defaults to false.  | [optional] |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |

### Return type
**GetDocumentResponse**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# DocumentRid
document_rid = None
# Optional[bool] | Whether to include a load token in the response. Only request a load token if you intend to edit the Document afterwards. Defaults to false.
include_load_token = None
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None


try:
    api_response = client.notepad.Document.get(
        document_rid, include_load_token=include_load_token, preview=preview
    )
    print("The get response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling Document.get: %s\n" % e)

```



### Authorization

Required scopes: [api:notepad-read]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | GetDocumentResponse  |  | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

