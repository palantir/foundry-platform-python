# SendEventResult

The result of sending an event. Indicates whether the event was accepted for asynchronous handling. A
`sessionNotReady` status means the session has not started and cannot accept events yet. Retry after a short
delay.


This is a discriminator type and does not contain any fields. Instead, it is a union
of of the models listed below.

This discriminator class uses the `type` field to differentiate between classes.

| Class | Value
| ------------ | -------------
SendEventAccepted | accepted
SendEventSessionNotReady | sessionNotReady


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
