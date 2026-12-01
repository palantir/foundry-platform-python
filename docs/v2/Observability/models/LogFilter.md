# LogFilter

Filter for log search. Operators (`eq`, `matches`, `in`, `isNull`) are the
discriminator; the `field` parameter names the Log property to filter on;
`value` is the operand. Compose with `and`, `or`, and `not`.

Not every operator is valid for every field; invalid combinations are rejected with
`InvalidSearchLogsFilter`. See `LogField` for the available fields.


This is a discriminator type and does not contain any fields. Instead, it is a union
of of the models listed below.

This discriminator class uses the `type` field to differentiate between classes.

| Class | Value
| ------------ | -------------
NotLogFilter | not
OrLogFilter | or
InLogFilter | in
AndLogFilter | and
IsNullLogFilter | isNull
EqLogFilter | eq
MatchesLogFilter | matches


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
