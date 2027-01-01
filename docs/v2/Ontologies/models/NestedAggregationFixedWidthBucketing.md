# NestedAggregationFixedWidthBucketing

Divides objects into buckets with the specified width.

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**property_identifier** | PropertyIdentifier | Yes |  |
**fixed_width** | float | Yes |  |
**include_null_values** | Optional[bool] | No | Includes a bucket that includes all objects where the specified property's value is null, returned in the sub-aggregation result's `nullValueBucket`.  |
**type** | Literal["fixedWidth"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
