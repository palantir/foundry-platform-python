# Log

Method | HTTP request | Release Stage |
------------- | ------------- | ----- |
[**search**](#search) | **POST** /v2/observability/logs/search | Private Beta |

# **search**
Search logs across multiple resources. Returns log lines in the internal format,
matching the optional filter, in chronological order. Default sort order is
time ascending (oldest first). Maximum page size is 100.

If neither `startTime` nor `endTime` is specified, log entries from the last 24
hours are returned.

Scoping by `traceOwningRid` may be relaxed in a future release.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**trace_owning_rid** | ResourceRid | The RID of the resource that owns the trace context to search within. |  |
**end_time** | Optional[datetime] | Return log entries emitted before this time (exclusive). Defaults to now. | [optional] |
**page_size** | Optional[PageSize] | The maximum number of log entries to return per page. Maximum value is 100.  | [optional] |
**page_token** | Optional[PageToken] | A token to retrieve the next page of results from a previous request.  | [optional] |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |
**start_time** | Optional[datetime] | Return log entries emitted at or after this time. Defaults to 24 hours ago. | [optional] |
**where** | Optional[LogFilter] | Optional filter to narrow the log search results. Supports filtering by log level, resource, log line content, and boolean combinations (and/or/not).  | [optional] |

### Return type
**SearchLogsResponse**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# ResourceRid | The RID of the resource that owns the trace context to search within.
trace_owning_rid = "ri.object-sentinel.main.monitor.f7c14421-54f4-4e9f-b6f2-1971b79d612b"
# Optional[datetime] | Return log entries emitted before this time (exclusive). Defaults to now.
end_time = None
# Optional[PageSize] | The maximum number of log entries to return per page. Maximum value is 100.
page_size = 100
# Optional[PageToken] | A token to retrieve the next page of results from a previous request.
page_token = "v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z"
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None
# Optional[datetime] | Return log entries emitted at or after this time. Defaults to 24 hours ago.
start_time = None
# Optional[LogFilter] | Optional filter to narrow the log search results. Supports filtering by log level, resource, log line content, and boolean combinations (and/or/not).
where = None


try:
    api_response = client.observability.Log.search(
        trace_owning_rid=trace_owning_rid,
        end_time=end_time,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
        start_time=start_time,
        where=where,
    )
    print("The search response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling Log.search: %s\n" % e)

```



### Authorization

Required scopes: [api:observability-read]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | SearchLogsResponse  |  | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

