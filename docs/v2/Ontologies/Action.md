# Action

Method | HTTP request | Release Stage |
------------- | ------------- | ----- |
[**apply**](#apply) | **POST** /v2/ontologies/{ontology}/actions/{action}/apply | Stable |
[**apply_batch**](#apply_batch) | **POST** /v2/ontologies/{ontology}/actions/{action}/applyBatch | Stable |
[**apply_batch_with_overrides**](#apply_batch_with_overrides) | **POST** /v2/ontologies/{ontology}/actions/{action}/applyBatchWithOverrides | Private Beta |
[**apply_with_overrides**](#apply_with_overrides) | **POST** /v2/ontologies/{ontology}/actions/{action}/applyWithOverrides | Private Beta |

# **apply**
Applies an action using the given parameters. 

Changes to objects or links stored in Object Storage V1 are eventually consistent and may take some time to be visible.
Edits to objects or links in Object Storage V2 will be visible immediately after the action completes.

Note that a 200 HTTP status code only indicates that the request was received and processed by the server. 
See the validation result in the response body to determine if the action was applied successfully.

Omitted parameters use their configured [default values](https://palantir.com/docs/foundry/action-types/parameters-default-value/).
Without a configured default, omitted scalar parameters resolve to null and list parameters resolve to empty lists.
Passing null explicitly does not use the parameter's default value. The resolved values must pass action validation.

For rules-based actions, a property edit configured to use a parameter writes the resolved parameter value.
Omitting that parameter does not by itself preserve the property's existing value.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**ontology** | OntologyIdentifier |  |  |
**action** | ActionTypeApiName | The API name of the action to apply. To find the API name for your action, use the **List action types** endpoint or check the **Ontology Manager**.  |  |
**parameters** | Dict[ParameterId, Optional[DataValue]] |  |  |
**attribution** | Optional[Attribution] | The Attribution to be used when executing this request.  | [optional] |
**branch** | Optional[FoundryBranch] | The Foundry branch to apply the action against. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.  | [optional] |
**options** | Optional[ApplyActionRequestOptions] |  | [optional] |
**scenario_rid** | Optional[OntologyScenarioRid] | The resource identifier of an ontology scenario to apply the action against.  | [optional] |
**sdk_package_rid** | Optional[SdkPackageRid] | The package rid of the generated SDK.  | [optional] |
**sdk_version** | Optional[SdkVersion] | The version of the generated SDK.  | [optional] |
**trace_parent** | Optional[TraceParent] | The W3C trace parent header included in the request.  | [optional] |
**trace_state** | Optional[TraceState] | The W3C trace state header included in the request.  | [optional] |
**transaction_id** | Optional[OntologyTransactionId] | The ID of an Ontology transaction to apply the action against. Transactions are an experimental feature and all workflows may not be supported.  | [optional] |

### Return type
**SyncApplyActionResponseV2**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# OntologyIdentifier
ontology = "palantir"
# ActionTypeApiName | The API name of the action to apply. To find the API name for your action, use the **List action types** endpoint or check the **Ontology Manager**.
action = "rename-employee"
# Dict[ParameterId, Optional[DataValue]]
parameters = {"id": 80060, "newName": "Anna Smith-Doe"}
# Optional[Attribution] | The Attribution to be used when executing this request.
attribution = None
# Optional[FoundryBranch] | The Foundry branch to apply the action against. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
branch = None
# Optional[ApplyActionRequestOptions]
options = None
# Optional[OntologyScenarioRid] | The resource identifier of an ontology scenario to apply the action against.
scenario_rid = None
# Optional[SdkPackageRid] | The package rid of the generated SDK.
sdk_package_rid = None
# Optional[SdkVersion] | The version of the generated SDK.
sdk_version = None
# Optional[TraceParent] | The W3C trace parent header included in the request.
trace_parent = None
# Optional[TraceState] | The W3C trace state header included in the request.
trace_state = None
# Optional[OntologyTransactionId] | The ID of an Ontology transaction to apply the action against. Transactions are an experimental feature and all workflows may not be supported.
transaction_id = None


try:
    api_response = client.ontologies.Action.apply(
        ontology,
        action,
        parameters=parameters,
        attribution=attribution,
        branch=branch,
        options=options,
        scenario_rid=scenario_rid,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        trace_parent=trace_parent,
        trace_state=trace_state,
        transaction_id=transaction_id,
    )
    print("The apply response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling Action.apply: %s\n" % e)

```



### Authorization

Required scopes: [api:ontologies-read, api:ontologies-write]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | SyncApplyActionResponseV2  | Success response. | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

# **apply_batch**
Applies multiple actions (of the same Action Type) using the given parameters.

Changes to objects or links stored in Object Storage V1 are eventually consistent and may take some time to be visible.
Edits to objects or links in Object Storage V2 will be visible immediately after the action completes.

Up to 20 actions may be applied in one call. Actions that only modify objects in Object Storage v2 and do not
call Functions may receive a higher limit.

Omitted parameters use their configured [default values](https://palantir.com/docs/foundry/action-types/parameters-default-value/).
Without a configured default, omitted scalar parameters resolve to null and list parameters resolve to empty lists.
Passing null explicitly does not use the parameter's default value. The resolved values must pass action validation.

For rules-based actions, a property edit configured to use a parameter writes the resolved parameter value.
Omitting that parameter does not by itself preserve the property's existing value.

Note that [notifications](https://palantir.com/docs/foundry/action-types/notifications/) are not currently supported by this endpoint.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**ontology** | OntologyIdentifier |  |  |
**action** | ActionTypeApiName | The API name of the action to apply. To find the API name for your action, use the **List action types** endpoint or check the **Ontology Manager**.  |  |
**requests** | List[BatchApplyActionRequestItem] |  |  |
**branch** | Optional[FoundryBranch] | The Foundry branch to apply the action against. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.  | [optional] |
**options** | Optional[BatchApplyActionRequestOptions] |  | [optional] |
**scenario_rid** | Optional[OntologyScenarioRid] | The resource identifier of an ontology scenario to apply the actions against.  | [optional] |
**sdk_package_rid** | Optional[SdkPackageRid] | The package rid of the generated SDK.  | [optional] |
**sdk_version** | Optional[SdkVersion] | The version of the generated SDK.  | [optional] |

### Return type
**BatchApplyActionResponseV2**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# OntologyIdentifier
ontology = "palantir"
# ActionTypeApiName | The API name of the action to apply. To find the API name for your action, use the **List action types** endpoint or check the **Ontology Manager**.
action = "rename-employee"
# List[BatchApplyActionRequestItem]
requests = [
    {"parameters": {"id": 80060, "newName": "Anna Smith-Doe"}},
    {"parameters": {"id": 80061, "newName": "Joe Bloggs"}},
]
# Optional[FoundryBranch] | The Foundry branch to apply the action against. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
branch = None
# Optional[BatchApplyActionRequestOptions]
options = None
# Optional[OntologyScenarioRid] | The resource identifier of an ontology scenario to apply the actions against.
scenario_rid = None
# Optional[SdkPackageRid] | The package rid of the generated SDK.
sdk_package_rid = None
# Optional[SdkVersion] | The version of the generated SDK.
sdk_version = None


try:
    api_response = client.ontologies.Action.apply_batch(
        ontology,
        action,
        requests=requests,
        branch=branch,
        options=options,
        scenario_rid=scenario_rid,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    print("The apply_batch response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling Action.apply_batch: %s\n" % e)

```



### Authorization

Required scopes: [api:ontologies-read, api:ontologies-write]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | BatchApplyActionResponseV2  | Success response. | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

# **apply_batch_with_overrides**
Applies multiple actions (of the same Action Type) with per-item overrides
for UniqueIdentifier and CurrentTime generated action parameters.

Changes to objects or links stored in Object Storage V1 are eventually consistent and may take some time to be visible.
Edits to objects or links in Object Storage V2 will be visible immediately after the action completes.

Up to 20 actions may be applied in one call. Actions that only modify objects in Object Storage v2 and do not
call Functions may receive a higher limit.

Note that [notifications](https://palantir.com/docs/foundry/action-types/notifications/) are not currently supported by this endpoint.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**ontology** | OntologyIdentifier |  |  |
**action** | ActionTypeApiName | The API name of the action to apply. To find the API name for your action, use the **List action types** endpoint or check the **Ontology Manager**.  |  |
**requests** | List[BatchApplyActionRequestItemWithOverrides] |  |  |
**branch** | Optional[FoundryBranch] | The Foundry branch to apply the action against. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.  | [optional] |
**options** | Optional[BatchApplyActionRequestOptions] |  | [optional] |
**preview** | Optional[PreviewMode] | A boolean flag that, when set to true, enables the use of beta features in preview mode.  | [optional] |
**scenario_rid** | Optional[OntologyScenarioRid] | The resource identifier of an ontology scenario to apply the actions against.  | [optional] |
**sdk_package_rid** | Optional[SdkPackageRid] | The package rid of the generated SDK.  | [optional] |
**sdk_version** | Optional[SdkVersion] | The version of the generated SDK.  | [optional] |

### Return type
**BatchApplyActionResponseV2**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# OntologyIdentifier
ontology = "palantir"
# ActionTypeApiName | The API name of the action to apply. To find the API name for your action, use the **List action types** endpoint or check the **Ontology Manager**.
action = "rename-employee"
# List[BatchApplyActionRequestItemWithOverrides]
requests = [
    {
        "parameters": {"id": 80060, "newName": "Anna Smith-Doe"},
        "overrides": {
            "uniqueIdentifierLinkIdValues": {
                "fd28fa5c-3028-4eca-bdc8-3be2c7949cd9": "4efdb11f-c1e3-417c-89fb-2225118b65e3"
            },
            "actionExecutionTime": "2025-10-25T13:00:00Z",
        },
    },
    {"parameters": {"id": 80061, "newName": "Joe Bloggs"}},
]
# Optional[FoundryBranch] | The Foundry branch to apply the action against. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
branch = None
# Optional[BatchApplyActionRequestOptions]
options = None
# Optional[PreviewMode] | A boolean flag that, when set to true, enables the use of beta features in preview mode.
preview = None
# Optional[OntologyScenarioRid] | The resource identifier of an ontology scenario to apply the actions against.
scenario_rid = None
# Optional[SdkPackageRid] | The package rid of the generated SDK.
sdk_package_rid = None
# Optional[SdkVersion] | The version of the generated SDK.
sdk_version = None


try:
    api_response = client.ontologies.Action.apply_batch_with_overrides(
        ontology,
        action,
        requests=requests,
        branch=branch,
        options=options,
        preview=preview,
        scenario_rid=scenario_rid,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
    )
    print("The apply_batch_with_overrides response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling Action.apply_batch_with_overrides: %s\n" % e)

```



### Authorization

Required scopes: [api:ontologies-read, api:ontologies-write]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | BatchApplyActionResponseV2  | Success response. | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

# **apply_with_overrides**
Same as regular apply action operation, but allows specifying overrides for UniqueIdentifier and
CurrentTime generated action parameters.


### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**ontology** | OntologyIdentifier |  |  |
**action** | ActionTypeApiName | The API name of the action to apply. To find the API name for your action, use the **List action types** endpoint or check the **Ontology Manager**.  |  |
**overrides** | ApplyActionOverrides |  |  |
**request** | ApplyActionRequestV2 |  |  |
**branch** | Optional[FoundryBranch] | The Foundry branch to apply the action against. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.  | [optional] |
**idempotency_key** | Optional[IdempotencyKey] | A client-generated random UUID that lets this request be retried without applying the action's Ontology edits more than once. Generate a new key for each logical request, and reuse it only to retry that request.  While an earlier request with the same key is being processed, retries fail with `ApplyActionAlreadyStarted`. Once it has succeeded, retries fail with `ApplyActionAlreadyCompleted` and the action is not applied again; the original edits and return value are not returned. If it failed, or its validation result was INVALID, retries  also fail, though not necessarily with the same error or response. Use a new key to apply the action again. A  key reused with different parameters or overrides is treated as a retry of the earlier request.  A request that is still processing after 10 minutes no longer blocks retries, which may then apply the action again. Keys are retained for one week. The key is ignored when `request.options.mode` is `VALIDATE_ONLY`.  Only Ontology edits are deduplicated. Side effects configured on the action type, such as notifications and webhooks, and the effects of functions called by the action are not guaranteed to happen only once.  | [optional] |
**preview** | Optional[PreviewMode] | A boolean flag that, when set to true, enables the use of beta features in preview mode.  | [optional] |
**scenario_rid** | Optional[OntologyScenarioRid] | The resource identifier of an ontology scenario to apply the action against.  | [optional] |
**sdk_package_rid** | Optional[SdkPackageRid] | The package rid of the generated SDK.  | [optional] |
**sdk_version** | Optional[SdkVersion] | The version of the generated SDK.  | [optional] |
**transaction_id** | Optional[OntologyTransactionId] | The ID of an Ontology transaction to apply the action against. Transactions are an experimental feature and all workflows may not be supported.  | [optional] |

### Return type
**SyncApplyActionResponseV2**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# OntologyIdentifier
ontology = "palantir"
# ActionTypeApiName | The API name of the action to apply. To find the API name for your action, use the **List action types** endpoint or check the **Ontology Manager**.
action = "rename-employee"
# ApplyActionOverrides
overrides = {
    "uniqueIdentifierLinkIdValues": {
        "fd28fa5c-3028-4eca-bdc8-3be2c7949cd9": "4efdb11f-c1e3-417c-89fb-2225118b65e3"
    },
    "actionExecutionTime": "2025-10-25T13:00:00Z",
}
# ApplyActionRequestV2
request = {"parameters": {"id": 80060, "newName": "Anna Smith-Doe"}}
# Optional[FoundryBranch] | The Foundry branch to apply the action against. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
branch = None
# Optional[IdempotencyKey] | A client-generated random UUID that lets this request be retried without applying the action's Ontology edits more than once. Generate a new key for each logical request, and reuse it only to retry that request.  While an earlier request with the same key is being processed, retries fail with `ApplyActionAlreadyStarted`. Once it has succeeded, retries fail with `ApplyActionAlreadyCompleted` and the action is not applied again; the original edits and return value are not returned. If it failed, or its validation result was INVALID, retries  also fail, though not necessarily with the same error or response. Use a new key to apply the action again. A  key reused with different parameters or overrides is treated as a retry of the earlier request.  A request that is still processing after 10 minutes no longer blocks retries, which may then apply the action again. Keys are retained for one week. The key is ignored when `request.options.mode` is `VALIDATE_ONLY`.  Only Ontology edits are deduplicated. Side effects configured on the action type, such as notifications and webhooks, and the effects of functions called by the action are not guaranteed to happen only once.
idempotency_key = None
# Optional[PreviewMode] | A boolean flag that, when set to true, enables the use of beta features in preview mode.
preview = None
# Optional[OntologyScenarioRid] | The resource identifier of an ontology scenario to apply the action against.
scenario_rid = None
# Optional[SdkPackageRid] | The package rid of the generated SDK.
sdk_package_rid = None
# Optional[SdkVersion] | The version of the generated SDK.
sdk_version = None
# Optional[OntologyTransactionId] | The ID of an Ontology transaction to apply the action against. Transactions are an experimental feature and all workflows may not be supported.
transaction_id = None


try:
    api_response = client.ontologies.Action.apply_with_overrides(
        ontology,
        action,
        overrides=overrides,
        request=request,
        branch=branch,
        idempotency_key=idempotency_key,
        preview=preview,
        scenario_rid=scenario_rid,
        sdk_package_rid=sdk_package_rid,
        sdk_version=sdk_version,
        transaction_id=transaction_id,
    )
    print("The apply_with_overrides response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling Action.apply_with_overrides: %s\n" % e)

```



### Authorization

Required scopes: [api:ontologies-read, api:ontologies-write]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | SyncApplyActionResponseV2  | Success response. | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

