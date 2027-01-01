# AggregationBucket

A bucket of objects that share the same key.

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**key** | AggregationBucketKey | Yes |  |
**metrics** | Dict[AggregationMetricName, AggregationMetricValue] | Yes | The metric values computed for this bucket, keyed by the requested metric name. A metric is omitted if it has no value.  |
**sub_aggregations** | Dict[SubAggregationName, SubAggregationResult] | Yes | The sub-aggregation results computed within this bucket, keyed by the requested name. |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
