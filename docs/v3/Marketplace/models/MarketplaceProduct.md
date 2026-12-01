# MarketplaceProduct

A product with a published version available for installation from a Marketplace.

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**description** | Optional[str] | No | The product description published with the version in `latestPublishedVersion`. Absent if that version has no description. |
**id** | ProductId | Yes | The product ID used with the parent Marketplace RID when registering an installation. |
**latest_published_version** | ProductVersionSummary | Yes | The latest published version available in this Marketplace. Its metadata and input API name support may differ from other versions of the product. |
**title** | str | Yes | The product title published with the version in `latestPublishedVersion`. |


[[Back to Model list]](../../../../README.md#models-v3-link) [[Back to API list]](../../../../README.md#apis-v3-link) [[Back to README]](../../../../README.md)
