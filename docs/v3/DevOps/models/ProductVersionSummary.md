# ProductVersionSummary

The latest published version of a product available in a particular Marketplace.

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**deprecated** | bool | Yes | Whether this version is deprecated. A deprecated version may still be available for installation. |
**semantic_version** | ProductSemanticVersion | Yes |  |
**supports_input_api_names** | bool | Yes | Whether input API names are enabled for this product version. Input API names are required to discover inputs for, or create an installation job that includes, this product version.  See more about [input API names](https://palantir.com/docs/foundry/foundry-devops/input-api-names/) in the user documentation. |
**version_id** | ProductVersionId | Yes |  |


[[Back to Model list]](../../../../README.md#models-v3-link) [[Back to API list]](../../../../README.md#apis-v3-link) [[Back to README]](../../../../README.md)
