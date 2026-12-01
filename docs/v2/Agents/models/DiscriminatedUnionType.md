# DiscriminatedUnionType

An object where the value is one of multiple known types. A value of this type is represented by a JSON object
where one property is named after the `discriminatorKey` field and the remaining properties satisfy the
constraints of the `fields` of the corresponding member. For example `{"type": "customer", "customerId": 123}`
or `{"type": "employee", "employeeId": "1ff8ceda-7354-4aea-8412-a7434164aca9"}`.


## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**discriminator_key** | str | Yes |  |
**members** | List[DiscriminatedUnionMember] | Yes |  |
**type** | Literal["discriminatedUnion"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
