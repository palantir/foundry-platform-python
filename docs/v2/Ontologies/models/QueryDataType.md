# QueryDataType

A union of all the types supported by Ontology Query parameters or outputs.


This is a discriminator type and does not contain any fields. Instead, it is a union
of of the models listed below.

This discriminator class uses the `type` field to differentiate between classes.

| Class | Value
| ------------ | -------------
DateType | date
OntologyInterfaceObjectType | interfaceObject
QueryStructType | struct
StringType | string
QueryAggregationRangeType | range
IntegerType | integer
ThreeDimensionalAggregation | threeDimensionalAggregation
FloatType | float
LongType | long
PrincipalDataType | principal
UnsupportedType | unsupported
AttachmentType | attachment
QueryArrayType | array
OntologyObjectSetType | objectSet
TwoDimensionalAggregation | twoDimensionalAggregation
QueryTypeReferenceType | typeReference
QueryVectorType | vector
GroupType | group
TimestampType | timestamp
QuerySetType | set
VoidType | void
EntrySetType | entrySet
DoubleType | double
QueryUnionType | union
GeoShapeType | geoshape
BooleanType | boolean
MarkingType | marking
MediaReferenceType | mediaReference
NullType | null
BinaryType | binary
OntologyInterfaceObjectSetType | interfaceObjectSet
UserType | user
OntologyObjectType | object


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
