# NestedAggregation

The root of a nested aggregation. Metrics at the root are computed over the entire object set. Each entry in
`subAggregations` divides the entire object set into buckets independently of the other entries.


## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**metrics** | Dict[AggregationMetricName, AggregationMetric] | Yes | The metrics to compute over the entire object set, keyed by a caller-chosen name. |
**sub_aggregations** | Dict[SubAggregationName, SubAggregation] | Yes | The sub-aggregations to compute over the entire object set, keyed by a caller-chosen name. |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
