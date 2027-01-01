# NestedAggregationDurationBucketing

Divides objects into buckets according to an interval. Note that this bucketing applies only on date and
timestamp types. When bucketing by `YEARS`, `QUARTERS`, `MONTHS`, or `WEEKS`, the `value` must be set to
`1`.

If `value` is `1`, buckets follow calendar intervals and may differ in length, for example months. If
`value` is greater than `1`, buckets have a fixed length, for example `2` `DAYS` is 48 hours.

Each bucket's key is the start of the bucket in UTC: an ISO 8601 date for date properties, or an ISO 8601
timestamp for timestamp properties. Buckets with no objects are included.


## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**property_identifier** | PropertyIdentifier | Yes |  |
**value** | int | Yes |  |
**unit** | TimeUnit | Yes |  |
**include_null_values** | Optional[bool] | No | Includes a bucket that includes all objects where the specified property's value is null, returned in the sub-aggregation result's `nullValueBucket`.  |
**type** | Literal["duration"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
