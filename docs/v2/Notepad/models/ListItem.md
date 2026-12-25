# ListItem

ListItem

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**id** | Optional[ElementId] | No |  |
**nest_level** | NestLevel | Yes | The first item in a list must have nest level 0, and each subsequent item can be at most one level deeper than the preceding item.  |
**checked** | Optional[bool] | No | Required for items in a CHECKED list and must be omitted for other list types. |
**content** | ListItemContent | Yes |  |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
