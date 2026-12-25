# AggregationBucketKey

The key of a bucket, encoded as follows:

| Bucketing    | JSON encoding                                                                 | Example                                   |
|--------------|-------------------------------------------------------------------------------|-------------------------------------------|
| `exact`      | The property value, or the `defaultValue` for the default bucket              | `"Acme"`                                  |
| `ranges`     | An object with the range's `startValue` and `endValue`, omitted if unbounded  | `{"startValue": 0, "endValue": 100}`      |
| `fixedWidth` | A number, the start of the bucket                                             | `100.0`                                   |
| `duration`   | An ISO 8601 date or timestamp string, the start of the bucket in UTC          | `"2021-05-01"`                            |


## Type
```python
Any
```


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
