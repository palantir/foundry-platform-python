# AggregationMetric

Specifies a metric to compute over the objects in a bucket.

This is a discriminator type and does not contain any fields. Instead, it is a union
of of the models listed below.

This discriminator class uses the `type` field to differentiate between classes.

| Class | Value
| ------------ | -------------
ApproximateDistinctMetric | approximateDistinct
AvgMetric | avg
MinMetric | min
MaxMetric | max
ApproximatePercentileMetric | approximatePercentile
CountMetric | count
SumMetric | sum
ExactDistinctMetric | exactDistinct


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
