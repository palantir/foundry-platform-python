# ListItemContent

The contents of a list item, either a run of inline elements, a single object card, or a single object
property media.


This is a discriminator type and does not contain any fields. Instead, it is a union
of of the models listed below.

This discriminator class uses the `type` field to differentiate between classes.

| Class | Value
| ------------ | -------------
ObjectCard | objectCard
Placeholder | placeholder
ListItemInlines | inlines
ObjectPropertyMedia | objectPropertyMedia


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
