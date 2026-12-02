# LogField

The Log property being filtered. Each field supports a specific set of operators:
- `level` (enum: FATAL/ERROR/WARN/INFO/DEBUG/TRACE): `eq`, `in`
- `resourceRid` (Filesystem.ResourceRid): `eq`, `in`
- `logLine` (string): `matches` — substring match against the serialized form of
  the log entry
- `originType` (enum: USER/FOUNDRY): `eq`, `in`


| **Value** |
| --------- |
| `"level"` |
| `"resourceRid"` |
| `"logLine"` |
| `"originType"` |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
