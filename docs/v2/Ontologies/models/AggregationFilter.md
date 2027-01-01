# AggregationFilter

Specifies which objects to include in a sub-aggregation or metric.

This is a discriminator type and does not contain any fields. Instead, it is a union
of of the models listed below.

This discriminator class uses the `type` field to differentiate between classes.

| Class | Value
| ------------ | -------------
NotAggregationFilter | not
OrAggregationFilter | or
InAggregationFilter | in
AndAggregationFilter | and
IsNullAggregationFilter | isNull
LtAggregationFilter | lt
GteAggregationFilter | gte
LteAggregationFilter | lte
EqualsAggregationFilter | eq
GtAggregationFilter | gt


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
