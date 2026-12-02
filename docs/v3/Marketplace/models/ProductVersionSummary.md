# ProductVersionSummary

The latest published version of a product available in a particular Marketplace.

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**deprecated** | bool | Yes | Whether this version is deprecated. A deprecated version may still be available for installation. |
**semantic_version** | ProductSemanticVersion | Yes |  |
**supports_input_api_names** | bool | Yes | Whether input API names are enabled for this product version. This does not guarantee that an installation job will pass other validations. |
**version_id** | ProductVersionId | Yes |  |


[[Back to Model list]](../../../../README.md#models-v3-link) [[Back to API list]](../../../../README.md#apis-v3-link) [[Back to README]](../../../../README.md)
