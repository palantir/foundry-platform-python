# LoadToken

An opaque token representing the version of a Document at the time when it was loaded. Pass it back in an
ApplyCondition when editing the Document. Clients must not parse or construct load tokens. Load tokens are
temporary resources intended for immediate use; the server will not recognize a load token that was provided
over an hour ago.


## Type
```python
str
```


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
