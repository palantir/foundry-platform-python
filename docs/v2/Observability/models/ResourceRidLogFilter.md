# ResourceRidLogFilter

Narrows results within the search scope to logs produced by any of these resources. This
does not expand the search scope; every matching log must also satisfy the selected scope.


## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**values** | List[ResourceRid] | Yes | Non-empty list of resource RIDs, any of which may match. |
**type** | Literal["resourceRid"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
