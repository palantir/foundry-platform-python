# NestedAggregationBucketBy

Specifies how to divide the objects in the parent bucket into buckets.

This is a discriminator type and does not contain any fields. Instead, it is a union
of of the models listed below.

This discriminator class uses the `type` field to differentiate between classes.

| Class | Value
| ------------ | -------------
NestedAggregationDurationBucketing | duration
NestedAggregationFixedWidthBucketing | fixedWidth
NestedAggregationRangesBucketing | ranges
NestedAggregationExactBucketing | exact


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
