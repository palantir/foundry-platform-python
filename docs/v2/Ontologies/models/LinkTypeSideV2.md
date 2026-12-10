# LinkTypeSideV2

`foreignKeyPropertyApiName` is the API name of the foreign key on this object type. If absent, the link is
either a m2m link or the linked object has the foreign key and this object type has the primary key.


## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**api_name** | LinkTypeApiName | Yes |  |
**display_name** | DisplayName | Yes |  |
**status** | ReleaseStatus | Yes |  |
**object_type_api_name** | ObjectTypeApiName | Yes |  |
**cardinality** | LinkTypeSideCardinality | Yes |  |
**foreign_key_property_api_name** | Optional[PropertyApiName] | No |  |
**forward** | Optional[bool] | No | Distinguishes the two sides of a link type: exactly one side is `true` and the other is `false`. This holds even for links between an object type and itself, where both sides belong to the same object type.  For one-to-many and one-to-one links, the forward side is the object type whose primary key is referenced. The other side holds the foreign key and returns `foreignKeyPropertyApiName`. For many-to-many links, one side is designated as forward.  |
**link_type_rid** | LinkTypeRid | Yes |  |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
