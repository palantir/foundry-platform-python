# AggregationMetricValue

The value of a metric, encoded as follows:

| Metric                                                     | JSON encoding                  | Example                  |
|------------------------------------------------------------|--------------------------------|--------------------------|
| `min`, `max`, `avg`, `sum` on a decimal property           | string                         | `"2.718281828"`          |
| `min`, `max`, `avg`, `sum` on a date property              | ISO 8601 date string           | `"2021-05-01"`           |
| `min`, `max`, `avg`, `sum` on a timestamp property         | ISO 8601 timestamp string      | `"2021-05-01T12:00:00Z"` |
| All other metrics                                          | number                         | `445600000`              |


## Type
```python
Any
```


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
