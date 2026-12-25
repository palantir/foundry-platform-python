# NestedAggregationResult

The metrics and sub-aggregations computed over a set of objects.

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**metrics** | Dict[AggregationMetricName, AggregationMetricValue] | Yes | The metric values, keyed by the requested metric name. A metric is omitted if it has no value, for example the average of a property with no values.  |
**sub_aggregations** | Dict[SubAggregationName, SubAggregationResult] | Yes | The sub-aggregation results, keyed by the requested name. |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
