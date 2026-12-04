# CurrentCredentialSecrets

Reuse this installation's current credential for the input. If the installation has no current credential for it, the
request fails with `InvalidInstallationInput` (reason `RESOURCE_UNAVAILABLE`). If the current credential's
secret names do not match those required by the target version, the job draft reports a validation error.

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**type** | Literal["current"] | Yes | None |


[[Back to Model list]](../../../../README.md#models-v3-link) [[Back to API list]](../../../../README.md#apis-v3-link) [[Back to README]](../../../../README.md)
