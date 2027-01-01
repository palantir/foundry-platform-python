# NestedAggregationExactBucketing

Divides objects into buckets according to an exact value.

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**property_identifier** | PropertyIdentifier | Yes |  |
**max_bucket_count** | Optional[int] | No | The maximum number of buckets to return. If omitted, defaults to 10,000.  If the parent bucket has more distinct values than this limit, the results may be approximate, and the request fails unless `accuracy` is `ALLOW_APPROXIMATE`. Objects in buckets beyond the limit are counted in the sub-aggregation result's `excludedItems`, and the sub-aggregation result's `accuracy` indicates whether the buckets are `ACCURATE` or `APPROXIMATE`.  |
**default_value** | Optional[PropertyValue] | No |  |
**include_null_values** | Optional[bool] | No | Includes a bucket that includes all objects where the specified property's value is null, returned in the sub-aggregation result's `nullValueBucket`. Cannot be used with defaultValue.  |
**type** | Literal["exact"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
