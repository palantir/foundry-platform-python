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
from foundry_sdk.v3.marketplace import errors as marketplace_errors
from foundry_sdk.v3.marketplace import models as marketplace_models


class MarketplaceProductClient:
    """
    The API client for the MarketplaceProduct Resource.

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

        self.with_streaming_response = _MarketplaceProductClientStreaming(self)
        self.with_raw_response = _MarketplaceProductClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def list(
        self,
        marketplace_rid: marketplace_models.MarketplaceRid,
        *,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> core.ResourceIterator[marketplace_models.MarketplaceProduct]:
        """
        List products with a published version available in this Marketplace, ordered by product creation time, newest
        first. Each product's metadata describes its latest published version, including deprecated versions.

        The default and maximum page size is 100. A page may be empty even when `nextPageToken` is present;
        continue paging until it is absent.

        Required scopes: [api:v3:marketplace-product:read:list]

        :param marketplace_rid:
        :type marketplace_rid: MarketplaceRid
        :param page_size:
        :type page_size: Optional[PageSize]
        :param page_token:
        :type page_token: Optional[PageToken]
        :param preview:
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: core.ResourceIterator[marketplace_models.MarketplaceProduct]

        :raises InvalidPageSize: The provided page size was negative. Page sizes must be greater than or equal to zero.
        :raises InvalidPageToken: The page token is invalid. Use the `nextPageToken` value returned by the previous response.
        :raises MarketplaceNotFound:
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v3/platform/marketplaces/{marketplaceRid}/products",
                query_params={
                    "pageSize": page_size,
                    "pageToken": page_token,
                    "preview": preview,
                },
                path_params={
                    "marketplaceRid": marketplace_rid,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=marketplace_models.ListMarketplaceProductsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "InvalidPageSize": core_errors.InvalidPageSize,
                    "InvalidPageToken": core_errors.InvalidPageToken,
                    "MarketplaceNotFound": marketplace_errors.MarketplaceNotFound,
                },
                response_mode=_sdk_internal.get("response_mode", "ITERATOR"),
            ),
        )


class _MarketplaceProductClientRaw:
    def __init__(self, client: MarketplaceProductClient) -> None:
        def list(_: marketplace_models.ListMarketplaceProductsResponse): ...

        self.list = core.with_raw_response(list, client.list)


class _MarketplaceProductClientStreaming:
    def __init__(self, client: MarketplaceProductClient) -> None:
        def list(_: marketplace_models.ListMarketplaceProductsResponse): ...

        self.list = core.with_streaming_response(list, client.list)


class AsyncMarketplaceProductClient:
    """
    The API client for the MarketplaceProduct Resource.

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

        self.with_streaming_response = _AsyncMarketplaceProductClientStreaming(self)
        self.with_raw_response = _AsyncMarketplaceProductClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def list(
        self,
        marketplace_rid: marketplace_models.MarketplaceRid,
        *,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> core.AsyncResourceIterator[marketplace_models.MarketplaceProduct]:
        """
        List products with a published version available in this Marketplace, ordered by product creation time, newest
        first. Each product's metadata describes its latest published version, including deprecated versions.

        The default and maximum page size is 100. A page may be empty even when `nextPageToken` is present;
        continue paging until it is absent.

        Required scopes: [api:v3:marketplace-product:read:list]

        :param marketplace_rid:
        :type marketplace_rid: MarketplaceRid
        :param page_size:
        :type page_size: Optional[PageSize]
        :param page_token:
        :type page_token: Optional[PageToken]
        :param preview:
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: core.AsyncResourceIterator[marketplace_models.MarketplaceProduct]

        :raises InvalidPageSize: The provided page size was negative. Page sizes must be greater than or equal to zero.
        :raises InvalidPageToken: The page token is invalid. Use the `nextPageToken` value returned by the previous response.
        :raises MarketplaceNotFound:
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v3/platform/marketplaces/{marketplaceRid}/products",
                query_params={
                    "pageSize": page_size,
                    "pageToken": page_token,
                    "preview": preview,
                },
                path_params={
                    "marketplaceRid": marketplace_rid,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=marketplace_models.ListMarketplaceProductsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "InvalidPageSize": core_errors.InvalidPageSize,
                    "InvalidPageToken": core_errors.InvalidPageToken,
                    "MarketplaceNotFound": marketplace_errors.MarketplaceNotFound,
                },
                response_mode=_sdk_internal.get("response_mode", "ITERATOR"),
            ),
        )


class _AsyncMarketplaceProductClientRaw:
    def __init__(self, client: AsyncMarketplaceProductClient) -> None:
        def list(_: marketplace_models.ListMarketplaceProductsResponse): ...

        self.list = core.async_with_raw_response(list, client.list)


class _AsyncMarketplaceProductClientStreaming:
    def __init__(self, client: AsyncMarketplaceProductClient) -> None:
        def list(_: marketplace_models.ListMarketplaceProductsResponse): ...

        self.list = core.async_with_streaming_response(list, client.list)
