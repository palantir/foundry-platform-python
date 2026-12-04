# CredentialSecrets

Supply `plaintext` secrets or use `current` to keep the installation's current credential.
Inspection returns `redacted` secret names, which cannot be submitted for installation.

This is a discriminator type and does not contain any fields. Instead, it is a union
of of the models listed below.

This discriminator class uses the `type` field to differentiate between classes.

| Class | Value
| ------------ | -------------
CurrentCredentialSecrets | current
PlaintextCredentialSecrets | plaintext
RedactedCredentialSecrets | redacted


[[Back to Model list]](../../../../README.md#models-v3-link) [[Back to API list]](../../../../README.md#apis-v3-link) [[Back to README]](../../../../README.md)
