# ModelStudioCheckpoint

Method | HTTP request | Release Stage |
------------- | ------------- | ----- |
[**list**](#list) | **GET** /v2/models/modelStudioCheckpoints | Public Beta |

# **list**
Lists the checkpoints you can view for the specified run, ordered by descending training progress. Omit `pageSize` or set it to `0` to request up to 100 checkpoints. Values above 100 are capped at 100. Negative values return `InvalidPageSize`.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**job_rid** | JobRid | The jobRid returned by the Model Studio run. |  |
**page_size** | Optional[PageSize] | The page size to use for the endpoint. | [optional] |
**page_token** | Optional[PageToken] | The page token indicates where to start paging. This should be omitted from the first page's request. To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response and use it to populate the `pageToken` field of the next request. | [optional] |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |

### Return type
**ListModelStudioCheckpointsResponse**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# JobRid | The jobRid returned by the Model Studio run.
job_rid = None
# Optional[PageSize] | The page size to use for the endpoint.
page_size = None
# Optional[PageToken] | The page token indicates where to start paging. This should be omitted from the first page's request. To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response and use it to populate the `pageToken` field of the next request.
page_token = None
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None


try:
    for model_studio_checkpoint in client.models.ModelStudioCheckpoint.list(
        job_rid=job_rid, page_size=page_size, page_token=page_token, preview=preview
    ):
        pprint(model_studio_checkpoint)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling ModelStudioCheckpoint.list: %s\n" % e)

```



### Authorization

Required scopes: [api:models-read]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | ListModelStudioCheckpointsResponse  |  | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

