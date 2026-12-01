# DataType

Describes the supported schema for a piece of data, for example an event payload or the data for a context
item.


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
