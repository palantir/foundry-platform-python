# LogLineContainsLogFilter

Matches the serialized log line against one or more non-empty snippets. `*` is a glob
wildcard matching zero or more characters; there is no literal-asterisk escape. A log
matches when its serialized line contains any of the provided snippets.


## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**values** | List[str] | Yes | Non-empty list of snippets, any of which may match. |
**type** | Literal["logLineContains"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
