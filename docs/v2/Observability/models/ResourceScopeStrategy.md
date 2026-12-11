# ResourceScopeStrategy

Determines how multiple selected resources are matched. `ANY_RELATED` returns a log when
any selected resource either produced the log or owns its trace. `CALL_CHAIN` returns a log
when its producing resource and trace-owning resource are both selected, showing activity
that connects the selected resources. When only trace-owning resources are selected,
`CALL_CHAIN` also includes logs produced by their downstream resources.

Both strategies behave the same when only one resource is selected.


| **Value** |
| --------- |
| `"ANY_RELATED"` |
| `"CALL_CHAIN"` |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
