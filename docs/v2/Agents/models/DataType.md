# DataType

Describes the supported schema for a piece of data, for example an event payload or the data for a context
item.

Values of the following types are represented directly in JSON:

| Type | JSON representation | Example |
| --- | --- | --- |
| `boolean` | A JSON boolean. | `true` |
| `integer` | A JSON number with no fractional component that fits in a signed 32-bit integer. | `123` |
| `long` | A JSON number with no fractional component that fits in a signed 64-bit integer. | `3000000000` |
| `float` | A finite 32-bit floating-point JSON number. | `1.5` |
| `double` | A finite 64-bit floating-point JSON number. | `3.14` |
| `short` | A JSON number with no fractional component that fits in a signed 16-bit integer. | `42` |
| `string` | A JSON string. | `"hello"` |
| `date` | A JSON string containing a local date of the form `YYYY-MM-DD`. | `"2026-01-15"` |
| `timestamp` | A JSON string of the form `YYYY-MM-DDTHH:MM:SS`, optionally followed by `Z` or a numeric UTC offset. | `"2026-01-15T12:30:00Z"` |

For other types, see the documentation on the types themselves.


This is a discriminator type and does not contain any fields. Instead, it is a union
of of the models listed below.

This discriminator class uses the `type` field to differentiate between classes.

| Class | Value
| ------------ | -------------
DateType | date
StructType | struct
StringType | string
NullableType | nullable
DoubleType | double
IntegerType | integer
FloatType | float
ListType | list
DiscriminatedUnionType | discriminatedUnion
LongType | long
BooleanType | boolean
ObjectSetType | objectSet
RecordType | record
ShortType | short
TimestampType | timestamp
ObjectReferenceType | object


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
