# ExecuteAsyncV2QueryRequest

ExecuteAsyncV2QueryRequest

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**query** | FunctionIdentifier | Yes |  |
**parameters** | Dict[ParameterId, Optional[DataValue]] | Yes |  |
**version** | Optional[FunctionVersion] | No | The exact semantic version to execute, for example `1.2.3` or `1.2.3-rc1`. The version must exist on the selected branch. If omitted, the default branch selects the highest published semantic version, excluding prereleases by default. A feature branch selects its highest visible version, including prereleases. Use `latestVersionResolution` and `includePrerelease` only when `version` is omitted.  |
**branch** | Optional[FoundryBranch] | No | The Foundry branch to execute the function from. If omitted, the default branch is used. |
**latest_version_resolution** | Optional[LatestVersionResolution] | No | Controls how the latest version is selected when `version` is omitted. `PUBLISH_TIME` is available when identifying the function by ontology and query API name on the default branch.  |
**include_prerelease** | Optional[IncludePrerelease] | No |  |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
