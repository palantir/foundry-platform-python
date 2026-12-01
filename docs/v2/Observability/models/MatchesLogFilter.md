# MatchesLogFilter

Matches log entries where the specified field contains the given substring.
Only valid for string-typed fields (currently `logLine`).


## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**field** | LogField | Yes |  |
**value** | str | Yes | Substring to match against, e.g. `"timeout"`. The `*` character is a glob wildcard matching zero or more characters at that position; for example, `"foo*bar"` matches any line where `"foo"` appears before `"bar"`. Consecutive `*` collapse. There is currently no way to match a literal `*`.  |
**type** | Literal["matches"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
