# ExecutionFilter

Filter for execution search. Operators (`eq`, `gte`, `lte`, `in`, `isNull`) are the
discriminator; the `field` parameter names the Execution property to filter on;
`value` is the operand. Compose with `and`, `or`, and `not`.

Not every operator is valid for every field; invalid combinations are rejected with
`InvalidExecutionFilter`. See `ExecutionField` for the available fields.


This is a discriminator type and does not contain any fields. Instead, it is a union
of of the models listed below.

This discriminator class uses the `type` field to differentiate between classes.

| Class | Value
| ------------ | -------------
NotExecutionFilter | not
OrExecutionFilter | or
InExecutionFilter | in
AndExecutionFilter | and
IsNullExecutionFilter | isNull
GteExecutionFilter | gte
EqExecutionFilter | eq
LteExecutionFilter | lte


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
