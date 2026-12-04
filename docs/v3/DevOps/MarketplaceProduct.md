# MarketplaceProduct

Method | HTTP request | Release Stage |
------------- | ------------- | ----- |
[**list**](#list) | **GET** /v3/platform/marketplaces/{marketplaceRid}/products | Public Beta |

# **list**
List products with a published version available in this Marketplace, ordered by product creation time, newest
first. Each product's metadata describes its latest published version, including deprecated versions.

The default and maximum page size is 100. Requests for a larger page size will be clamped to 100.
If `pageSize` is 0, the default page size is used. Negative values are rejected.
A page may be empty even when `nextPageToken` is present; continue paging until it is absent.

### Parameters

Name | Type | Description  | Notes |
------------- | ------------- | ------------- | ------------- |
**marketplace_rid** | MarketplaceRid |  |  |
**page_size** | Optional[PageSize] |  | [optional] |
**page_token** | Optional[PageToken] |  | [optional] |
**preview** | Optional[PreviewMode] |  | [optional] |

### Return type
**ListMarketplaceProductsResponse**

### Example

```python
from foundry_sdk.v3 import FoundryClient
import foundry_sdk
from pprint import pprint

client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")

# MarketplaceRid
marketplace_rid = None
# Optional[PageSize]
page_size = None
# Optional[PageToken]
page_token = None
# Optional[PreviewMode]
preview = None


try:
    for marketplace_product in client.dev_ops.Marketplace.Product.list(
        marketplace_rid, page_size=page_size, page_token=page_token, preview=preview
    ):
        pprint(marketplace_product)
except foundry_sdk.PalantirRPCException as e:
    print("HTTP error when calling Product.list: %s\n" % e)

```



### Authorization

Required scopes: [api:v3:marketplace-product:read:list]

See [README](../../../README.md#authorization)

### HTTP response details
| Status Code | Type        | Description | Content Type |
|-------------|-------------|-------------|------------------|
**200** | ListMarketplaceProductsResponse  |  | application/json |

[[Back to top]](#) [[Back to API list]](../../../README.md#apis-v3-link) [[Back to Model list]](../../../README.md#models-v3-link) [[Back to README]](../../../README.md)

