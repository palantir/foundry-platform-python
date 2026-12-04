#  Copyright 2024 Palantir Technologies, Inc.
#
#  Licensed under the Apache License, Version 2.0 (the "License");
#  you may not use this file except in compliance with the License.
#  You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
#  Unless required by applicable law or agreed to in writing, software
#  distributed under the License is distributed on an "AS IS" BASIS,
#  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#  See the License for the specific language governing permissions and
#  limitations under the License.


import typing

import pydantic
import typing_extensions

from foundry_sdk import _core as core
from foundry_sdk import _errors as errors
from foundry_sdk.v3.core import errors as core_errors
from foundry_sdk.v3.core import models as core_models
from foundry_sdk.v3.dev_ops import errors as dev_ops_errors
from foundry_sdk.v3.dev_ops import models as dev_ops_models


class MarketplaceProductReleaseVersionClient:
    """
    The API client for the MarketplaceProductReleaseVersion Resource.

    :param auth: Your auth configuration.
    :param hostname: The hostname supplier for resolving base URLs.
    :param config: Optionally specify the configuration for the HTTP session.
    """

    def __init__(
        self,
        auth: core.Auth,
        hostname: typing.Union[str, core.HostnameSupplier],
        config: typing.Optional[core.Config] = None,
    ):
        self._auth = auth
        if isinstance(hostname, core.HostnameSupplier):
            self._hostname_supplier = hostname
        else:
            self._hostname_supplier = core.create_hostname_supplier(hostname, config)
        self._hostname = self._hostname_supplier.get_hostname()
        self._config = config
        self._api_client = core.ApiClient(
            auth=auth, hostname=self._hostname_supplier, config=config
        )

        self.with_streaming_response = _MarketplaceProductReleaseVersionClientStreaming(self)
        self.with_raw_response = _MarketplaceProductReleaseVersionClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def list(
        self,
        marketplace_rid: dev_ops_models.MarketplaceRid,
        product_id: dev_ops_models.ProductId,
        *,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> core.ResourceIterator[dev_ops_models.MarketplaceProductReleaseVersion]:
        """
        List published versions of a product available in this Marketplace, ordered by semantic version descending
        (major, then minor, then patch), with version UUID descending as the tie-breaker. Includes deprecated versions.

        The default and maximum page size is 100. Requests for a larger page size will be clamped to 100.
        If `pageSize` is 0, the default page size is used. Negative values are rejected.
        A page may be empty even when `nextPageToken` is present; continue paging until it is absent.

        Required scopes: [api:v3:marketplace-product-release-version:read:list]

        :param marketplace_rid:
        :type marketplace_rid: MarketplaceRid
        :param product_id:
        :type product_id: ProductId
        :param page_size:
        :type page_size: Optional[PageSize]
        :param page_token:
        :type page_token: Optional[PageToken]
        :param preview:
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: core.ResourceIterator[dev_ops_models.MarketplaceProductReleaseVersion]

        :raises InvalidPageSize: The provided page size is outside the allowed range for this operation.
        :raises InvalidPageToken: The page token is invalid. Use the `nextPageToken` value returned by the previous response.
        :raises MarketplaceNotFound:
        :raises MarketplaceProductNotFound:
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v3/platform/marketplaces/{marketplaceRid}/products/{productId}/releaseVersions",
                query_params={
                    "pageSize": page_size,
                    "pageToken": page_token,
                    "preview": preview,
                },
                path_params={
                    "marketplaceRid": marketplace_rid,
                    "productId": product_id,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=dev_ops_models.ListMarketplaceProductReleaseVersionsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "InvalidPageSize": core_errors.InvalidPageSize,
                    "InvalidPageToken": core_errors.InvalidPageToken,
                    "MarketplaceNotFound": dev_ops_errors.MarketplaceNotFound,
                    "MarketplaceProductNotFound": dev_ops_errors.MarketplaceProductNotFound,
                },
                response_mode=_sdk_internal.get("response_mode", "ITERATOR"),
            ),
        )


class _MarketplaceProductReleaseVersionClientRaw:
    def __init__(self, client: MarketplaceProductReleaseVersionClient) -> None:
        def list(_: dev_ops_models.ListMarketplaceProductReleaseVersionsResponse): ...

        self.list = core.with_raw_response(list, client.list)


class _MarketplaceProductReleaseVersionClientStreaming:
    def __init__(self, client: MarketplaceProductReleaseVersionClient) -> None:
        def list(_: dev_ops_models.ListMarketplaceProductReleaseVersionsResponse): ...

        self.list = core.with_streaming_response(list, client.list)


class AsyncMarketplaceProductReleaseVersionClient:
    """
    The API client for the MarketplaceProductReleaseVersion Resource.

    :param auth: Your auth configuration.
    :param hostname: The hostname supplier for resolving base URLs.
    :param config: Optionally specify the configuration for the HTTP session.
    """

    def __init__(
        self,
        auth: core.Auth,
        hostname: typing.Union[str, core.HostnameSupplier],
        config: typing.Optional[core.Config] = None,
    ):
        self._auth = auth
        if isinstance(hostname, core.HostnameSupplier):
            self._hostname_supplier = hostname
        else:
            self._hostname_supplier = core.create_hostname_supplier(hostname, config)
        self._hostname = self._hostname_supplier.get_hostname()
        self._config = config
        self._api_client = core.AsyncApiClient(
            auth=auth, hostname=self._hostname_supplier, config=config
        )

        self.with_streaming_response = _AsyncMarketplaceProductReleaseVersionClientStreaming(self)
        self.with_raw_response = _AsyncMarketplaceProductReleaseVersionClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def list(
        self,
        marketplace_rid: dev_ops_models.MarketplaceRid,
        product_id: dev_ops_models.ProductId,
        *,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> core.AsyncResourceIterator[dev_ops_models.MarketplaceProductReleaseVersion]:
        """
        List published versions of a product available in this Marketplace, ordered by semantic version descending
        (major, then minor, then patch), with version UUID descending as the tie-breaker. Includes deprecated versions.

        The default and maximum page size is 100. Requests for a larger page size will be clamped to 100.
        If `pageSize` is 0, the default page size is used. Negative values are rejected.
        A page may be empty even when `nextPageToken` is present; continue paging until it is absent.

        Required scopes: [api:v3:marketplace-product-release-version:read:list]

        :param marketplace_rid:
        :type marketplace_rid: MarketplaceRid
        :param product_id:
        :type product_id: ProductId
        :param page_size:
        :type page_size: Optional[PageSize]
        :param page_token:
        :type page_token: Optional[PageToken]
        :param preview:
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: core.AsyncResourceIterator[dev_ops_models.MarketplaceProductReleaseVersion]

        :raises InvalidPageSize: The provided page size is outside the allowed range for this operation.
        :raises InvalidPageToken: The page token is invalid. Use the `nextPageToken` value returned by the previous response.
        :raises MarketplaceNotFound:
        :raises MarketplaceProductNotFound:
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v3/platform/marketplaces/{marketplaceRid}/products/{productId}/releaseVersions",
                query_params={
                    "pageSize": page_size,
                    "pageToken": page_token,
                    "preview": preview,
                },
                path_params={
                    "marketplaceRid": marketplace_rid,
                    "productId": product_id,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=dev_ops_models.ListMarketplaceProductReleaseVersionsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "InvalidPageSize": core_errors.InvalidPageSize,
                    "InvalidPageToken": core_errors.InvalidPageToken,
                    "MarketplaceNotFound": dev_ops_errors.MarketplaceNotFound,
                    "MarketplaceProductNotFound": dev_ops_errors.MarketplaceProductNotFound,
                },
                response_mode=_sdk_internal.get("response_mode", "ITERATOR"),
            ),
        )


class _AsyncMarketplaceProductReleaseVersionClientRaw:
    def __init__(self, client: AsyncMarketplaceProductReleaseVersionClient) -> None:
        def list(_: dev_ops_models.ListMarketplaceProductReleaseVersionsResponse): ...

        self.list = core.async_with_raw_response(list, client.list)


class _AsyncMarketplaceProductReleaseVersionClientStreaming:
    def __init__(self, client: AsyncMarketplaceProductReleaseVersionClient) -> None:
        def list(_: dev_ops_models.ListMarketplaceProductReleaseVersionsResponse): ...

        self.list = core.async_with_streaming_response(list, client.list)
