# SubAggregation

Divides the objects in the parent bucket into buckets, and computes metrics and further sub-aggregations for
each bucket. Sibling sub-aggregations are computed independently over the same parent bucket.


## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**bucket_by** | NestedAggregationBucketBy | Yes |  |
**where** | Optional[AggregationFilter] | No |  |
**order_by** | List[AggregationOrdering] | Yes | The order in which to return buckets. Metric orderings must reference a metric defined in this sub-aggregation's `metrics`. If empty, buckets are returned in an unspecified order.  |
**metrics** | Dict[AggregationMetricName, AggregationMetric] | Yes | The metrics to compute for each bucket, keyed by a caller-chosen name. |
**sub_aggregations** | Dict[SubAggregationName, SubAggregation] | Yes | The sub-aggregations to compute within each bucket, keyed by a caller-chosen name. |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
