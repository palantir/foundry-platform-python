# CurrentInstallationInput

A fulfilled input of the installation, including how its current value was supplied.

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**source** | InputSource | Yes | The mechanism that supplied the current value. |
**value** | InputValue | Yes | The current value, which may use a different representation from the one supplied. Credential values contain only secret names. To keep the same credential in a later job for this installation, use `current`. |


[[Back to Model list]](../../../../README.md#models-v3-link) [[Back to API list]](../../../../README.md#apis-v3-link) [[Back to README]](../../../../README.md)
