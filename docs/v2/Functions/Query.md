# Query

Method | HTTP request | Release Stage |
------------- | ------------- | ----- |
[**execute**](#execute) | **POST** /v2/functions/queries/{queryApiName}/execute | Public Beta |
[**execute_async**](#execute_async) | **POST** /v2/functions/queries/{queryApiName}/executeAsync | Private Beta |
[**execute_async_v2**](#execute_async_v2) | **POST** /v2/functions/queries/executeAsyncV2 | Private Beta |
[**get**](#get) | **GET** /v2/functions/queries/{queryApiName} | Public Beta |
[**get_by_rid**](#get_by_rid) | **GET** /v2/functions/queries/getByRid | Public Beta |
[**get_by_rid_batch**](#get_by_rid_batch) | **POST** /v2/functions/queries/getByRidBatch | Public Beta |
[**streaming_execute**](#streaming_execute) | **POST** /v2/functions/queries/{queryApiName}/streamingExecute | Public Beta |
[**streaming_execute_events**](#streaming_execute_events) | **POST** /v2/functions/queries/{queryApiName}/streamingExecuteEvents | Private Beta |

# **execute**
Executes a Query and returns the result as a single JSON object. By default, this executes
the highest semantic version of the query, excluding pre-release versions. To resolve the
most recently published version instead, including pre-release versions, set
`latestVersionResolution` to `PUBLISH_TIME`.

This endpoint executes global (non-ontology-scoped) query functions. For ontology-scoped
functions, use the equivalent endpoint under
`/v2/ontologies/{ontology}/queries/{queryApiName}/execute`. For streaming or incremental
result delivery, use `streamingExecute`.

Entry-set, object, and interface-object values and object-set inputs are not supported; use `executeAsync`.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**query_api_name** | QueryApiName |  |  |
**parameters** | Dict[ParameterId, Optional[DataValue]] |  |  |
**attribution** | Optional[Attribution] |  | [optional] |
**branch** | Optional[FoundryBranch] | The Foundry branch to execute the query from. If not specified, the default branch is used. When provided without `version`, the latest version on this branch is used. When provided with `version`, the specified version must exist on the branch.  | [optional] |
**include_prerelease** | Optional[IncludePrerelease] |  | [optional] |
**latest_version_resolution** | Optional[LatestVersionResolution] |  | [optional] |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |
**trace_parent** | Optional[TraceParent] |  | [optional] |
**trace_state** | Optional[TraceState] |  | [optional] |
**transaction_id** | Optional[TransactionId] | The ID of a transaction to read from. Transactions are an experimental feature and not all workflows may be supported. | [optional] |
**version** | Optional[FunctionVersion] | The version of the query to execute. When used with `branch`, the specified version must exist on the branch.  | [optional] |

### Return type
**ExecuteQueryResponse**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# QueryApiName
query_api_name = None
# Dict[ParameterId, Optional[DataValue]]
parameters = {"price": 29.99}
# Optional[Attribution]
attribution = None
# Optional[FoundryBranch] | The Foundry branch to execute the query from. If not specified, the default branch is used. When provided without `version`, the latest version on this branch is used. When provided with `version`, the specified version must exist on the branch.
branch = "ri.branch..branch.d827184f-ee0e-4351-8b70-efbe51e07252"
# Optional[IncludePrerelease]
include_prerelease = None
# Optional[LatestVersionResolution]
latest_version_resolution = "PUBLISH_TIME"
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None
# Optional[TraceParent]
trace_parent = None
# Optional[TraceState]
trace_state = None
# Optional[TransactionId] | The ID of a transaction to read from. Transactions are an experimental feature and not all workflows may be supported.
transaction_id = None
# Optional[FunctionVersion] | The version of the query to execute. When used with `branch`, the specified version must exist on the branch.
version = "1.2.3"


try:
    api_response = client.functions.Query.execute(
        query_api_name,
        parameters=parameters,
        attribution=attribution,
        branch=branch,
        include_prerelease=include_prerelease,
        latest_version_resolution=latest_version_resolution,
        preview=preview,
        trace_parent=trace_parent,
        trace_state=trace_state,
        transaction_id=transaction_id,
        version=version,
    )
    print("The execute response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling Query.execute: %s\n" % e)

```



### Authorization

Required scopes: [api:functions-execute]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | ExecuteQueryResponse  |  | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

# **execute_async**
Submits a Query for asynchronous execution. Returns either an execution ID
for polling, or the complete result if execution finished immediately.

Use the Execution resource's getResult endpoint to poll for the
result of a submitted execution.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**query_api_name** | QueryApiName |  |  |
**parameters** | Dict[ParameterId, Optional[DataValue]] |  |  |
**attribution** | Optional[Attribution] |  | [optional] |
**branch** | Optional[FoundryBranch] | The Foundry branch to execute the query from. If not specified, the default branch is used. When provided without `version`, the latest version on this branch is used. When provided with `version`, the specified version must exist on the branch.  | [optional] |
**include_prerelease** | Optional[IncludePrerelease] |  | [optional] |
**latest_version_resolution** | Optional[LatestVersionResolution] |  | [optional] |
**ontology** | Optional[OntologyIdentifier] | Optional ontology identifier (RID or API name).  Used to resolve ontology-bound API names for this request, including queries, objects, and links.  | [optional] |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |
**scenario_rid** | Optional[ScenarioRid] | The resource identifier of an ontology scenario to execute the query on. If omitted, no explicit scenario is used.  | [optional] |
**sdk_package_rid** | Optional[SdkPackageRid] | The package rid of the generated SDK. | [optional] |
**sdk_version** | Optional[SdkVersion] | The version of the generated SDK. | [optional] |
**trace_parent** | Optional[TraceParent] |  | [optional] |
**trace_state** | Optional[TraceState] |  | [optional] |
**transaction_id** | Optional[TransactionId] | The ID of a transaction to read from. Transactions are an experimental feature and not all workflows may be supported. | [optional] |
**version** | Optional[FunctionVersion] | The version of the query to execute. When used with `branch`, the specified version must exist on the branch.  | [optional] |

### Return type
**ExecuteQueryAsyncResponse**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# QueryApiName
query_api_name = None
# Dict[ParameterId, Optional[DataValue]]
parameters = {"price": 29.99}
# Optional[Attribution]
attribution = None
# Optional[FoundryBranch] | The Foundry branch to execute the query from. If not specified, the default branch is used. When provided without `version`, the latest version on this branch is used. When provided with `version`, the specified version must exist on the branch.
branch = "ri.branch..branch.d827184f-ee0e-4351-8b70-efbe51e07252"
# Optional[IncludePrerelease]
include_prerelease = None
# Optional[LatestVersionResolution]
latest_version_resolution = "PUBLISH_TIME"
# Optional[OntologyIdentifier] | Optional ontology identifier (RID or API name).  Used to resolve ontology-bound API names for this request, including queries, objects, and links.
ontology = "example-ontology"
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None
# Optional[ScenarioRid] | The resource identifier of an ontology scenario to execute the query on. If omitted, no explicit scenario is used.
scenario_rid = None
# Optional[SdkPackageRid] | The package rid of the generated SDK.
sdk_package_rid = None
# Optional[SdkVersion] | The version of the generated SDK.
sdk_version = None
# Optional[TraceParent]
trace_parent = None
# Optional[TraceState]
trace_state = None
# Optional[TransactionId] | The ID of a transaction to read from. Transactions are an experimental feature and not all workflows may be supported.
transaction_id = None
# Optional[FunctionVersion] | The version of the query to execute. When used with `branch`, the specified version must exist on the branch.
version = "1.2.3"


try:
    api_response = client.functions.Query.execute_async(
        query_api_name,
        parameters=parameters,
        attribution=attribution,
        branch=branch,
        include_prerelease=include_prerelease,
        latest_version_resolution=latest_version_resolution,
        ontology=ontology,
        preview=preview,
        scenario_rid=scenario_rid,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        trace_parent=trace_parent,
        trace_state=trace_state,
        transaction_id=transaction_id,
        version=version,
    )
    print("The execute_async response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling Query.execute_async: %s\n" % e)

```



### Authorization

Required scopes: [api:functions-execute]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | ExecuteQueryAsyncResponse  |  | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

# **execute_async_v2**
Submits a function for asynchronous execution. Identify the function by its ontology and query API name,
or by its function RID. A RID can identify a function without a query API name. Returns the result if
execution finishes immediately, or an execution ID to poll with `Execution.getResult`.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**parameters** | Dict[ParameterId, Optional[DataValue]] |  |  |
**query** | FunctionIdentifier |  |  |
**attribution** | Optional[Attribution] |  | [optional] |
**branch** | Optional[FoundryBranch] | The Foundry branch to execute the function from. If omitted, the default branch is used. | [optional] |
**include_prerelease** | Optional[IncludePrerelease] |  | [optional] |
**latest_version_resolution** | Optional[LatestVersionResolution] | Controls how the latest version is selected when `version` is omitted. `PUBLISH_TIME` is available when identifying the function by ontology and query API name on the default branch.  | [optional] |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |
**scenario_rid** | Optional[ScenarioRid] | The resource identifier of an ontology scenario to execute the query on. If omitted, no explicit scenario is used.  | [optional] |
**sdk_package_rid** | Optional[SdkPackageRid] | The package rid of the generated SDK. Not supported for a function identified by RID.  | [optional] |
**sdk_version** | Optional[SdkVersion] | The version of the generated SDK. Not supported for a function identified by RID.  | [optional] |
**trace_parent** | Optional[TraceParent] |  | [optional] |
**trace_state** | Optional[TraceState] |  | [optional] |
**transaction_id** | Optional[TransactionId] | The ID of a transaction to read from. Transactions are an experimental feature and not all workflows may be supported. | [optional] |
**version** | Optional[FunctionVersion] | The exact semantic version to execute, for example `1.2.3` or `1.2.3-rc1`. The version must exist on the selected branch. If omitted, the default branch selects the highest published semantic version, excluding prereleases by default. A feature branch selects its highest visible version, including prereleases. Use `latestVersionResolution` and `includePrerelease` only when `version` is omitted.  | [optional] |

### Return type
**ExecuteQueryAsyncResponse**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# Dict[ParameterId, Optional[DataValue]]
parameters = {"price": 29.99}
# FunctionIdentifier
query = {"type": "ontology", "ontology": "myOntology", "apiName": "myQueryFunction"}
# Optional[Attribution]
attribution = None
# Optional[FoundryBranch] | The Foundry branch to execute the function from. If omitted, the default branch is used.
branch = "ri.branch..branch.d827184f-ee0e-4351-8b70-efbe51e07252"
# Optional[IncludePrerelease]
include_prerelease = None
# Optional[LatestVersionResolution] | Controls how the latest version is selected when `version` is omitted. `PUBLISH_TIME` is available when identifying the function by ontology and query API name on the default branch.
latest_version_resolution = "PUBLISH_TIME"
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None
# Optional[ScenarioRid] | The resource identifier of an ontology scenario to execute the query on. If omitted, no explicit scenario is used.
scenario_rid = None
# Optional[SdkPackageRid] | The package rid of the generated SDK. Not supported for a function identified by RID.
sdk_package_rid = None
# Optional[SdkVersion] | The version of the generated SDK. Not supported for a function identified by RID.
sdk_version = None
# Optional[TraceParent]
trace_parent = None
# Optional[TraceState]
trace_state = None
# Optional[TransactionId] | The ID of a transaction to read from. Transactions are an experimental feature and not all workflows may be supported.
transaction_id = None
# Optional[FunctionVersion] | The exact semantic version to execute, for example `1.2.3` or `1.2.3-rc1`. The version must exist on the selected branch. If omitted, the default branch selects the highest published semantic version, excluding prereleases by default. A feature branch selects its highest visible version, including prereleases. Use `latestVersionResolution` and `includePrerelease` only when `version` is omitted.
version = "1.2.3"


try:
    api_response = client.functions.Query.execute_async_v2(
        parameters=parameters,
        query=query,
        attribution=attribution,
        branch=branch,
        include_prerelease=include_prerelease,
        latest_version_resolution=latest_version_resolution,
        preview=preview,
        scenario_rid=scenario_rid,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        trace_parent=trace_parent,
        trace_state=trace_state,
        transaction_id=transaction_id,
        version=version,
    )
    print("The execute_async_v2 response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling Query.execute_async_v2: %s\n" % e)

```



### Authorization

Required scopes: [api:functions-execute]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | ExecuteQueryAsyncResponse  |  | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

# **get**
Gets a specific query type with the given API name. By default, this returns the highest semantic
version of the query, excluding pre-release versions. To resolve the most recently published version
instead, including pre-release versions, set `latestVersionResolution` to `PUBLISH_TIME`.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**query_api_name** | QueryApiName |  |  |
**include_prerelease** | Optional[IncludePrerelease] |  | [optional] |
**latest_version_resolution** | Optional[LatestVersionResolution] |  | [optional] |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |
**version** | Optional[FunctionVersion] |  | [optional] |

### Return type
**Query**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# QueryApiName
query_api_name = None
# Optional[IncludePrerelease]
include_prerelease = None
# Optional[LatestVersionResolution]
latest_version_resolution = None
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None
# Optional[FunctionVersion]
version = None


try:
    api_response = client.functions.Query.get(
        query_api_name,
        include_prerelease=include_prerelease,
        latest_version_resolution=latest_version_resolution,
        preview=preview,
        version=version,
    )
    print("The get response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling Query.get: %s\n" % e)

```



### Authorization

Required scopes: [api:functions-read]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | Query  |  | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

# **get_by_rid**
Gets a specific query type with the given RID. By default, this gets the latest version of the query.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**rid** | FunctionRid |  |  |
**include_prerelease** | Optional[bool] | When no version is specified and this flag is set to true, the latest version resolution will consider prerelease versions (e.g., 1.2.3-beta could be returned as the latest). When false, only stable versions are considered when determining the latest version.  Defaults to false.  | [optional] |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |
**version** | Optional[FunctionVersion] |  | [optional] |

### Return type
**Query**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# FunctionRid
rid = None
# Optional[bool] | When no version is specified and this flag is set to true, the latest version resolution will consider prerelease versions (e.g., 1.2.3-beta could be returned as the latest). When false, only stable versions are considered when determining the latest version.  Defaults to false.
include_prerelease = None
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None
# Optional[FunctionVersion]
version = None


try:
    api_response = client.functions.Query.get_by_rid(
        rid=rid, include_prerelease=include_prerelease, preview=preview, version=version
    )
    print("The get_by_rid response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling Query.get_by_rid: %s\n" % e)

```



### Authorization

Required scopes: [api:functions-read]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | Query  |  | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

# **get_by_rid_batch**
Gets a list of query types by RID in bulk. By default, this gets the latest version of each query.

Queries are filtered from the response if they don't exist or the requesting token lacks the required 
permissions.

The maximum batch size for this endpoint is 100.

### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**body** | List[GetByRidQueriesBatchRequestElement] | Body of the request |  |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |

### Return type
**GetByRidQueriesBatchResponse**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# List[GetByRidQueriesBatchRequestElement] | Body of the request
body = [
    {
        "rid": "ri.function-registry.main.function.8cb2d957-f0e6-4e0c-81de-e701bd54b18c",
        "version": "1.2.3",
    }
]
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None


try:
    api_response = client.functions.Query.get_by_rid_batch(body, preview=preview)
    print("The get_by_rid_batch response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling Query.get_by_rid_batch: %s\n" % e)

```



### Authorization

Required scopes: [api:functions-read]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | GetByRidQueriesBatchResponse  |  | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

# **streaming_execute**
Executes a Query and returns results as a Server-Sent Events (`text/event-stream`) stream.
By default, this executes the highest semantic version of the query, excluding pre-release
versions. To resolve the most recently published version instead, including pre-release
versions, set `latestVersionResolution` to `PUBLISH_TIME`.

This endpoint supports all Query functions. Each SSE event's `data` field is a JSON-encoded
`StreamingExecuteQueryResponse` – either a data batch (`type: data`) carrying one or more
result values, or an error (`type: error`) emitted before stream termination if execution
fails. Non-streaming functions emit a single data event containing the entire result;
streaming functions emit a data event per batch as results become available.

Per the Server-Sent Events specification, each event is terminated by a blank line:

```
data: {"type":"data","value":[{"productId":"SKU-001","price":29.99}]}

data: {"type":"error","errorCode":"INVALID_ARGUMENT","errorName":"QueryRuntimeError","errorInstanceId":"3f8a9c7b-2e4d-4a1f-9b8c-7d6e5f4a3b2c","errorDescription":"Division by zero","parameters":{}}

```


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**query_api_name** | QueryApiName |  |  |
**parameters** | Dict[ParameterId, Optional[DataValue]] |  |  |
**attribution** | Optional[Attribution] |  | [optional] |
**branch** | Optional[FoundryBranch] | The Foundry branch to execute the query from. If not specified, the default branch is used. When provided without `version`, the latest version on this branch is used. When provided with `version`, the specified version must exist on the branch.  | [optional] |
**include_prerelease** | Optional[IncludePrerelease] |  | [optional] |
**latest_version_resolution** | Optional[LatestVersionResolution] |  | [optional] |
**ontology** | Optional[OntologyIdentifier] | Optional ontology identifier (RID or API name). When provided, executes an ontology-scoped function. When omitted, executes a global function.  | [optional] |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |
**trace_parent** | Optional[TraceParent] |  | [optional] |
**trace_state** | Optional[TraceState] |  | [optional] |
**transaction_id** | Optional[TransactionId] | The ID of a transaction to read from. Transactions are an experimental feature and not all workflows may be supported. | [optional] |
**version** | Optional[FunctionVersion] | The version of the query to execute. When used with `branch`, the specified version must exist on the branch.  | [optional] |

### Return type
**StreamingExecuteQueryResponse**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# QueryApiName
query_api_name = None
# Dict[ParameterId, Optional[DataValue]]
parameters = {"price": 29.99}
# Optional[Attribution]
attribution = None
# Optional[FoundryBranch] | The Foundry branch to execute the query from. If not specified, the default branch is used. When provided without `version`, the latest version on this branch is used. When provided with `version`, the specified version must exist on the branch.
branch = "ri.branch..branch.d827184f-ee0e-4351-8b70-efbe51e07252"
# Optional[IncludePrerelease]
include_prerelease = None
# Optional[LatestVersionResolution]
latest_version_resolution = "PUBLISH_TIME"
# Optional[OntologyIdentifier] | Optional ontology identifier (RID or API name). When provided, executes an ontology-scoped function. When omitted, executes a global function.
ontology = "example-ontology"
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None
# Optional[TraceParent]
trace_parent = None
# Optional[TraceState]
trace_state = None
# Optional[TransactionId] | The ID of a transaction to read from. Transactions are an experimental feature and not all workflows may be supported.
transaction_id = None
# Optional[FunctionVersion] | The version of the query to execute. When used with `branch`, the specified version must exist on the branch.
version = "1.2.3"


try:
    api_response = client.functions.Query.streaming_execute(
        query_api_name,
        parameters=parameters,
        attribution=attribution,
        branch=branch,
        include_prerelease=include_prerelease,
        latest_version_resolution=latest_version_resolution,
        ontology=ontology,
        preview=preview,
        trace_parent=trace_parent,
        trace_state=trace_state,
        transaction_id=transaction_id,
        version=version,
    )
    print("The streaming_execute response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling Query.streaming_execute: %s\n" % e)

```



### Authorization

Required scopes: [api:functions-execute]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | StreamingExecuteQueryResponse  |  | text/event-stream |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

# **streaming_execute_events**
Executes a Query and returns results as a Server-Sent Events (`text/event-stream`) stream.
By default, this executes the highest semantic version of the query, excluding pre-release
versions. To resolve the most recently published version instead, including pre-release
versions, set `latestVersionResolution` to `PUBLISH_TIME`.

This endpoint supports all Query functions. Each SSE event's `data` field is a JSON-encoded
`StreamingExecuteQueryResponse` – either a data batch (`type: data`) carrying one or more
result values, or an error (`type: error`) emitted before stream termination if execution
fails. Non-streaming functions emit a single data event containing the entire result;
streaming functions emit a data event per batch as results become available.

Per the Server-Sent Events specification, each event is terminated by a blank line:

```
data: {"type":"data","value":[{"productId":"SKU-001","price":29.99}]}

data: {"type":"error","errorCode":"INVALID_ARGUMENT","errorName":"QueryRuntimeError","errorInstanceId":"3f8a9c7b-2e4d-4a1f-9b8c-7d6e5f4a3b2c","errorDescription":"Division by zero","parameters":{}}

```


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**query_api_name** | QueryApiName |  |  |
**parameters** | Dict[ParameterId, Optional[DataValue]] |  |  |
**attribution** | Optional[Attribution] |  | [optional] |
**branch** | Optional[FoundryBranch] | The Foundry branch to execute the query from. If not specified, the default branch is used. When provided without `version`, the latest version on this branch is used. When provided with `version`, the specified version must exist on the branch.  | [optional] |
**include_prerelease** | Optional[IncludePrerelease] |  | [optional] |
**latest_version_resolution** | Optional[LatestVersionResolution] |  | [optional] |
**ontology** | Optional[OntologyIdentifier] | Optional ontology identifier (RID or API name). When provided, executes an ontology-scoped function. When omitted, executes a global function.  | [optional] |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |
**trace_parent** | Optional[TraceParent] |  | [optional] |
**trace_state** | Optional[TraceState] |  | [optional] |
**transaction_id** | Optional[TransactionId] | The ID of a transaction to read from. Transactions are an experimental feature and not all workflows may be supported. | [optional] |
**version** | Optional[FunctionVersion] | The version of the query to execute. When used with `branch`, the specified version must exist on the branch.  | [optional] |

### Return type
**StreamingExecuteQueryResponse**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# QueryApiName
query_api_name = None
# Dict[ParameterId, Optional[DataValue]]
parameters = {"price": 29.99}
# Optional[Attribution]
attribution = None
# Optional[FoundryBranch] | The Foundry branch to execute the query from. If not specified, the default branch is used. When provided without `version`, the latest version on this branch is used. When provided with `version`, the specified version must exist on the branch.
branch = "ri.branch..branch.d827184f-ee0e-4351-8b70-efbe51e07252"
# Optional[IncludePrerelease]
include_prerelease = None
# Optional[LatestVersionResolution]
latest_version_resolution = "PUBLISH_TIME"
# Optional[OntologyIdentifier] | Optional ontology identifier (RID or API name). When provided, executes an ontology-scoped function. When omitted, executes a global function.
ontology = "example-ontology"
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None
# Optional[TraceParent]
trace_parent = None
# Optional[TraceState]
trace_state = None
# Optional[TransactionId] | The ID of a transaction to read from. Transactions are an experimental feature and not all workflows may be supported.
transaction_id = None
# Optional[FunctionVersion] | The version of the query to execute. When used with `branch`, the specified version must exist on the branch.
version = "1.2.3"


try:
    api_response = client.functions.Query.streaming_execute_events(
        query_api_name,
        parameters=parameters,
        attribution=attribution,
        branch=branch,
        include_prerelease=include_prerelease,
        latest_version_resolution=latest_version_resolution,
        ontology=ontology,
        preview=preview,
        trace_parent=trace_parent,
        trace_state=trace_state,
        transaction_id=transaction_id,
        version=version,
    )
    print("The streaming_execute_events response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling Query.streaming_execute_events: %s\n" % e)

```



### Authorization

Required scopes: [api:functions-execute]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | StreamingExecuteQueryResponse  |  | text/event-stream |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

