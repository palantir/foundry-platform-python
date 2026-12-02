# QueryAggregationRangeType

A range represented as an object with optional `startValue` (inclusive) and `endValue` (exclusive)
fields. Each bound has the type specified by `subType`. An absent bound is unbounded.


## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**sub_type** | QueryAggregationRangeSubType | Yes |  |
**type** | Literal["range"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
