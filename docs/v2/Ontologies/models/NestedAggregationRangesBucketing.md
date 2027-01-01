# NestedAggregationRangesBucketing

Divides objects into buckets according to specified ranges.

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**property_identifier** | PropertyIdentifier | Yes |  |
**ranges** | List[NestedAggregationRange] | Yes |  |
**include_null_values** | Optional[bool] | No | Includes a bucket that includes all objects where the specified property's value is null, returned in the sub-aggregation result's `nullValueBucket`.  |
**type** | Literal["ranges"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
