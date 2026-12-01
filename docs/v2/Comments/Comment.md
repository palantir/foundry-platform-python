# Comment

Method | HTTP request | Release Stage |
------------- | ------------- | ----- |
[**search**](#search) | **POST** /v2/comments/search | Private Beta |

# **search**
Search for comments on a specific Foundry resource identified by its RID. Supports any resource type
(objects, datasets, etc.). Includes pagination and configurable sort order.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**resource_rid** | RID | The RID of the Foundry resource to retrieve comments for (objects, datasets, etc.). |  |
**page_size** | Optional[PageSize] | The number of comments to return per page. Defaults to 100, with a maximum of 1000.  | [optional] |
**page_token** | Optional[PageToken] | Token for retrieving the next page of results from a previous request. | [optional] |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |
**sort_order** | Optional[SortOrder] | The order to sort comments. Defaults to NEWEST_TO_OLDEST. | [optional] |

### Return type
**SearchCommentsResponse**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# RID | The RID of the Foundry resource to retrieve comments for (objects, datasets, etc.).
resource_rid = None
# Optional[PageSize] | The number of comments to return per page. Defaults to 100, with a maximum of 1000.
page_size = 100
# Optional[PageToken] | Token for retrieving the next page of results from a previous request.
page_token = "v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z"
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None
# Optional[SortOrder] | The order to sort comments. Defaults to NEWEST_TO_OLDEST.
sort_order = "NEWEST_TO_OLDEST"


try:
    api_response = client.comments.Comment.search(
        resource_rid=resource_rid,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
        sort_order=sort_order,
    )
    print("The search response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling Comment.search: %s\n" % e)

```



### Authorization

Required scopes: [api:comments-read]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | SearchCommentsResponse  |  | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

