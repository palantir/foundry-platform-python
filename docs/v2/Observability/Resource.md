# Resource

Method | HTTP request | Release Stage |
------------- | ------------- | ----- |
[**list_executions**](#list_executions) | **POST** /v2/observability/resources/{resourceRid}/listExecutions | Public Beta |

# **list_executions**
List recent executions (function runs, automation runs, etc.) for a given resource.
Returns execution summaries ordered by most recent first.
Only completed executions are included in the results.

If neither `startTime` nor `endTime` is specified, executions from the last 24 hours
are returned.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**resource_rid** | ResourceRid | The Resource Identifier (RID) of the Foundry resource.  |  |
**end_time** | Optional[datetime] | Return executions that started before this time (exclusive). Defaults to now. | [optional] |
**page_size** | Optional[PageSize] | The maximum number of executions to return per page. Maximum value is 100.  | [optional] |
**page_token** | Optional[PageToken] | A token to retrieve the next page of results from a previous request.  | [optional] |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |
**start_time** | Optional[datetime] | Return executions that started at or after this time. Defaults to 24 hours ago. | [optional] |
**where** | Optional[ExecutionFilter] | Optional filter to narrow the execution results. | [optional] |

### Return type
**ListExecutionsResponse**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# ResourceRid | The Resource Identifier (RID) of the Foundry resource.
resource_rid = "ri.function-registry.main.function.c26f11c8-cdb3-4f44-9f5d-9816ea1c82da"
# Optional[datetime] | Return executions that started before this time (exclusive). Defaults to now.
end_time = None
# Optional[PageSize] | The maximum number of executions to return per page. Maximum value is 100.
page_size = 100
# Optional[PageToken] | A token to retrieve the next page of results from a previous request.
page_token = "v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z"
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None
# Optional[datetime] | Return executions that started at or after this time. Defaults to 24 hours ago.
start_time = None
# Optional[ExecutionFilter] | Optional filter to narrow the execution results.
where = None


try:
    api_response = client.observability.Resource.list_executions(
        resource_rid,
        end_time=end_time,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
        start_time=start_time,
        where=where,
    )
    print("The list_executions response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling Resource.list_executions: %s\n" % e)

```



### Authorization

Required scopes: [api:observability-read]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | ListExecutionsResponse  |  | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

