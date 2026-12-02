# ObjectReferenceType

A reference to an object of a specific object type in the Ontology. A value of this type is represented by a
JSON object of the format `{"ontologyRid": "ri.ontology.main.ontology.def0ca71-bafa-4a0b-9575-5174961ac9d2", "objectTypeApiName": "Customer", "primaryKey": {"customerId": 123}}`,
where `primaryKey` is an object where the keys are `propertyApiName` and the values are values of the given
property type.


## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**ontology_api_name** | OntologyApiName | Yes |  |
**object_type_api_name** | ObjectTypeApiName | Yes |  |
**type** | Literal["object"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
