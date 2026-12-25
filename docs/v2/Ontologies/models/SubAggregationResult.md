# SubAggregationResult

The buckets produced by a `SubAggregation`.

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**accuracy** | AggregationAccuracy | Yes |  |
**excluded_items** | int | Yes | The number of objects in the parent bucket that belong to buckets that were not returned because the sub-aggregation exceeded its maximum number of buckets.  |
**buckets** | List[AggregationBucket] | Yes | The buckets of this sub-aggregation, in the order requested by the sub-aggregation's `orderBy`. |
**null_value_bucket** | Optional[NestedAggregationResult] | No |  |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
