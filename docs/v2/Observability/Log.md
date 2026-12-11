# Log

Method | HTTP request | Release Stage |
------------- | ------------- | ----- |
[**search**](#search) | **POST** /v2/observability/logs/search | Private Beta |

# **search**
Search logs across a non-empty resource or project scope, optionally narrowed by a
`where` filter. Matching logs are sorted by time; the default sort order is
`TIME_DESC`. The default and maximum page size is 25.

If neither `startTime` nor `endTime` is specified, log entries from the last 24
hours are returned. A search returns at most 250 logs. The response indicates when
additional matching logs were truncated.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**scope** | LogSearchScope | Non-empty resource or project scope to search. |  |
**end_time** | Optional[datetime] | Return log entries emitted before this time (exclusive). Defaults to now. | [optional] |
**page_size** | Optional[PageSize] | The maximum number of log entries to return per page. Defaults to 25 and cannot exceed 25.  | [optional] |
**page_token** | Optional[PageToken] | A token to retrieve the next page of results from a previous request.  | [optional] |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |
**sort_order** | Optional[LogSortOrder] | Sort order for matching logs. Defaults to `TIME_DESC`. | [optional] |
**start_time** | Optional[datetime] | Return log entries emitted at or after this time. Defaults to 24 hours before `endTime`.  | [optional] |
**where** | Optional[LogFilter] | Optional filter to narrow results. Use `and` to require multiple clauses.  | [optional] |

### Return type
**SearchLogsResponse**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# LogSearchScope | Non-empty resource or project scope to search.
scope = None
# Optional[datetime] | Return log entries emitted before this time (exclusive). Defaults to now.
end_time = None
# Optional[PageSize] | The maximum number of log entries to return per page. Defaults to 25 and cannot exceed 25.
page_size = 100
# Optional[PageToken] | A token to retrieve the next page of results from a previous request.
page_token = "v1.QnVpbGQgdGhlIEZ1dHVyZTogaHR0cHM6Ly93d3cucGFsYW50aXIuY29tL2NhcmVlcnMvP2xldmVyLXNvdXJjZSU1YiU1ZD1BUElEb2NzI29wZW4tcG9zaXRpb25z"
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None
# Optional[LogSortOrder] | Sort order for matching logs. Defaults to `TIME_DESC`.
sort_order = "TIME_DESC"
# Optional[datetime] | Return log entries emitted at or after this time. Defaults to 24 hours before `endTime`.
start_time = None
# Optional[LogFilter] | Optional filter to narrow results. Use `and` to require multiple clauses.
where = None


try:
    api_response = client.observability.Log.search(
        scope=scope,
        end_time=end_time,
        page_size=page_size,
        page_token=page_token,
        preview=preview,
        sort_order=sort_order,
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

