# TemplateParameterDateTimeValue

DateTime parameter value

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**timestamp** | Long | Yes | The number of milliseconds since Unix epoch (January 1, 1970 00:00:00 UTC). |
**timezone** | ZoneId | Yes | The timezone associated with the DateTime value. Only IANA timezones are accepted (a two part timezone ID in the form of Area/Location, e.g. 'America/New_York').  |
**type** | Literal["dateTime"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
