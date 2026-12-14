# ModelStudio

Method | HTTP request | Release Stage |
------------- | ------------- | ----- |
[**create**](#create) | **POST** /v2/models/modelStudios | Public Beta |
[**get**](#get) | **GET** /v2/models/modelStudios/{modelStudioRid} | Public Beta |
[**launch**](#launch) | **POST** /v2/models/modelStudios/{modelStudioRid}/launch | Public Beta |

# **create**
Creates a new Model Studio.

### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**name** | str | The name of the Model Studio. |  |
**parent_folder_rid** | FolderRid | The RID of the parent folder where the studio will be created. |  |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |

### Return type
**ModelStudio**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# str | The name of the Model Studio.
name = None
# FolderRid | The RID of the parent folder where the studio will be created.
parent_folder_rid = "ri.compass.main.folder.c410f510-2937-420e-8ea3-8c9bcb3c1791"
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None


try:
    api_response = client.models.ModelStudio.create(
        name=name, parent_folder_rid=parent_folder_rid, preview=preview
    )
    print("The create response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling ModelStudio.create: %s\n" % e)

```



### Authorization

Required scopes: [api:models-write]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | ModelStudio  | The created ModelStudio | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

# **get**
Gets details about a Model Studio by its RID.

### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**model_studio_rid** | ModelStudioRid |  |  |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |

### Return type
**ModelStudio**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# ModelStudioRid
model_studio_rid = None
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None


try:
    api_response = client.models.ModelStudio.get(model_studio_rid, preview=preview)
    print("The get response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling ModelStudio.get: %s\n" % e)

```



### Authorization

Required scopes: [api:models-read]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | ModelStudio  |  | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

# **launch**
Launches a new training run for the Model Studio using the latest configuration version.

### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**model_studio_rid** | ModelStudioRid |  |  |
**branch** | Optional[FoundryBranch] | The Foundry branch to launch the run on, specified as either its RID or dataset branch identifier. The value must identify a global branch. Non-global branch names, including `main` and `master`, are rejected with `FoundryBranchNotFound`. If omitted, uses the latest configuration version on the default branch.  | [optional] |
**preview** | Optional[PreviewMode] | Enables the use of preview functionality. | [optional] |
**resume_from_checkpoint_rid** | Optional[ModelStudioCheckpointRid] | Resume training from this checkpoint. The checkpoint must belong to the same studio, configuration version, and branch, and the trainer must support resuming. Omit this parameter to start training from scratch.  | [optional] |

### Return type
**ModelStudioRun**

### Example

```python
from foundry_sdk import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# ModelStudioRid
model_studio_rid = None
# Optional[FoundryBranch] | The Foundry branch to launch the run on, specified as either its RID or dataset branch identifier. The value must identify a global branch. Non-global branch names, including `main` and `master`, are rejected with `FoundryBranchNotFound`. If omitted, uses the latest configuration version on the default branch.
branch = None
# Optional[PreviewMode] | Enables the use of preview functionality.
preview = None
# Optional[ModelStudioCheckpointRid] | Resume training from this checkpoint. The checkpoint must belong to the same studio, configuration version, and branch, and the trainer must support resuming. Omit this parameter to start training from scratch.
resume_from_checkpoint_rid = None


try:
    api_response = client.models.ModelStudio.launch(
        model_studio_rid,
        branch=branch,
        preview=preview,
        resume_from_checkpoint_rid=resume_from_checkpoint_rid,
    )
    print("The launch response:\n")
    pprint(api_response)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling ModelStudio.launch: %s\n" % e)

```



### Authorization

Required scopes: [api:models-write]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | ModelStudioRun  |  | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v2-link) [[Back to Model list]](../../../README.md#models-v2-link) [[Back to README]](../../../README.md)

