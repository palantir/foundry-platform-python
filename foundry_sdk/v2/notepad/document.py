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
from foundry_sdk.v2.core import models as core_models
from foundry_sdk.v2.filesystem import errors as filesystem_errors
from foundry_sdk.v2.notepad import errors as notepad_errors
from foundry_sdk.v2.notepad import models as notepad_models


class DocumentClient:
    """
    The API client for the Document Resource.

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

        self.with_streaming_response = _DocumentClientStreaming(self)
        self.with_raw_response = _DocumentClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def create(
        self,
        *,
        parent_folder_rid: notepad_models.FolderRid,
        content: typing.Optional[notepad_models.DocumentContent] = None,
        document_name: typing.Optional[str] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> notepad_models.Document:
        """
        Creates a Document in the specified parent folder, optionally with a name and content.


        Required scopes: [api:notepad-write]

        :param parent_folder_rid: The parent folder to create the Document in.
        :type parent_folder_rid: FolderRid
        :param content: The content of the Document. If omitted, the Document is created empty.
        :type content: Optional[DocumentContent]
        :param document_name: The name of the Document. If not provided, a name will be generated.
        :type document_name: Optional[str]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: notepad_models.Document

        :raises CreateNotepadDocumentPermissionDenied: Could not create the Document.
        :raises CreatePlaceholderNotSupported: Placeholder elements cannot be included in DocumentContent when creating a Document.
        :raises FolderNotFound: The given Folder could not be found.
        :raises InvalidColor: The provided color is not valid. Only CSS colors are supported (e.g. "#RRGGBB", "rgb(255,0,0)", "red").
        :raises InvalidDisplayName: The display name of a resource should not be exactly `.` or `..`, contain a forward slash `/` and must be less than or equal to 700 characters.
        :raises InvalidFolder: The given resource is not a Folder.
        :raises InvalidListItemChecked: The list item's `checked` property is invalid. It must be present for items in a CHECKED list and absent for items in other lists. See reason for details.
        :raises InvalidListItemNestLevel: The list item's `nestLevel` is invalid. The first item must have nest level 0, and later items must be at most one level deeper than the previous item. See reason for details.
        :raises InvalidListItems: The list's `items` field is invalid. For example, a list must contain at least one list item. See reason for details.
        :raises InvalidUrl: The provided URL is not valid.
        :raises MissingHyperlinkText: Hyperlinks require at least one character of text.
        :raises ObjectNotFound: An object referenced in the document content could not be found, or the user does not have access to it.
        :raises PropertyNotFound: A property referenced in the document content could not be found on the referenced object, or the user does not have access to it.
        :raises ResourceNameAlreadyExists: The provided resource name is already in use by another resource in the same folder.
        :raises SetElementIdNotSupported: Element IDs are generated by the server. Clients cannot generate element IDs when creating a Document or inserting content into an existing Document. When editing, clients can reference and update existing elements.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/notepad/documents",
                query_params={
                    "preview": preview,
                },
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=notepad_models.CreateDocumentRequest(
                    parent_folder_rid=parent_folder_rid,
                    document_name=document_name,
                    content=content,
                ),
                response_type=notepad_models.Document,
                request_timeout=request_timeout,
                throwable_errors={
                    "CreateNotepadDocumentPermissionDenied": notepad_errors.CreateNotepadDocumentPermissionDenied,
                    "CreatePlaceholderNotSupported": notepad_errors.CreatePlaceholderNotSupported,
                    "FolderNotFound": filesystem_errors.FolderNotFound,
                    "InvalidColor": notepad_errors.InvalidColor,
                    "InvalidDisplayName": filesystem_errors.InvalidDisplayName,
                    "InvalidFolder": filesystem_errors.InvalidFolder,
                    "InvalidListItemChecked": notepad_errors.InvalidListItemChecked,
                    "InvalidListItemNestLevel": notepad_errors.InvalidListItemNestLevel,
                    "InvalidListItems": notepad_errors.InvalidListItems,
                    "InvalidUrl": notepad_errors.InvalidUrl,
                    "MissingHyperlinkText": notepad_errors.MissingHyperlinkText,
                    "ObjectNotFound": notepad_errors.ObjectNotFound,
                    "PropertyNotFound": notepad_errors.PropertyNotFound,
                    "ResourceNameAlreadyExists": filesystem_errors.ResourceNameAlreadyExists,
                    "SetElementIdNotSupported": notepad_errors.SetElementIdNotSupported,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def get(
        self,
        document_rid: notepad_models.DocumentRid,
        *,
        include_load_token: typing.Optional[bool] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> notepad_models.GetDocumentResponse:
        """
        Loads the contents of a Document.

        Elements that this API cannot represent, that cannot be loaded, or that the caller does not have access
        to are returned as "placeholder" elements. Requests made with scoped tokens may return additional
        placeholders.

        Clients should be aware that new Block or Inline subtypes may be added to this endpoint in the future,
        and some elements that are currently returned as placeholders will instead be returned as those new
        subtypes.


        Required scopes: [api:notepad-read]

        :param document_rid:
        :type document_rid: DocumentRid
        :param include_load_token: Whether to include a load token in the response. Only request a load token if you intend to edit the Document afterwards. Defaults to false.
        :type include_load_token: Optional[bool]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: notepad_models.GetDocumentResponse

        :raises DocumentNotFound: The requested document was not found.
        :raises GetNotepadDocumentPermissionDenied: Could not get the Document.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/notepad/documents/{documentRid}/get",
                query_params={
                    "includeLoadToken": include_load_token,
                    "preview": preview,
                },
                path_params={
                    "documentRid": document_rid,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=notepad_models.GetDocumentResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "DocumentNotFound": notepad_errors.DocumentNotFound,
                    "GetNotepadDocumentPermissionDenied": notepad_errors.GetNotepadDocumentPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _DocumentClientRaw:
    def __init__(self, client: DocumentClient) -> None:
        def create(_: notepad_models.Document): ...
        def get(_: notepad_models.GetDocumentResponse): ...

        self.create = core.with_raw_response(create, client.create)
        self.get = core.with_raw_response(get, client.get)


class _DocumentClientStreaming:
    def __init__(self, client: DocumentClient) -> None:
        def create(_: notepad_models.Document): ...
        def get(_: notepad_models.GetDocumentResponse): ...

        self.create = core.with_streaming_response(create, client.create)
        self.get = core.with_streaming_response(get, client.get)


class AsyncDocumentClient:
    """
    The API client for the Document Resource.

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

        self.with_streaming_response = _AsyncDocumentClientStreaming(self)
        self.with_raw_response = _AsyncDocumentClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def create(
        self,
        *,
        parent_folder_rid: notepad_models.FolderRid,
        content: typing.Optional[notepad_models.DocumentContent] = None,
        document_name: typing.Optional[str] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[notepad_models.Document]:
        """
        Creates a Document in the specified parent folder, optionally with a name and content.


        Required scopes: [api:notepad-write]

        :param parent_folder_rid: The parent folder to create the Document in.
        :type parent_folder_rid: FolderRid
        :param content: The content of the Document. If omitted, the Document is created empty.
        :type content: Optional[DocumentContent]
        :param document_name: The name of the Document. If not provided, a name will be generated.
        :type document_name: Optional[str]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[notepad_models.Document]

        :raises CreateNotepadDocumentPermissionDenied: Could not create the Document.
        :raises CreatePlaceholderNotSupported: Placeholder elements cannot be included in DocumentContent when creating a Document.
        :raises FolderNotFound: The given Folder could not be found.
        :raises InvalidColor: The provided color is not valid. Only CSS colors are supported (e.g. "#RRGGBB", "rgb(255,0,0)", "red").
        :raises InvalidDisplayName: The display name of a resource should not be exactly `.` or `..`, contain a forward slash `/` and must be less than or equal to 700 characters.
        :raises InvalidFolder: The given resource is not a Folder.
        :raises InvalidListItemChecked: The list item's `checked` property is invalid. It must be present for items in a CHECKED list and absent for items in other lists. See reason for details.
        :raises InvalidListItemNestLevel: The list item's `nestLevel` is invalid. The first item must have nest level 0, and later items must be at most one level deeper than the previous item. See reason for details.
        :raises InvalidListItems: The list's `items` field is invalid. For example, a list must contain at least one list item. See reason for details.
        :raises InvalidUrl: The provided URL is not valid.
        :raises MissingHyperlinkText: Hyperlinks require at least one character of text.
        :raises ObjectNotFound: An object referenced in the document content could not be found, or the user does not have access to it.
        :raises PropertyNotFound: A property referenced in the document content could not be found on the referenced object, or the user does not have access to it.
        :raises ResourceNameAlreadyExists: The provided resource name is already in use by another resource in the same folder.
        :raises SetElementIdNotSupported: Element IDs are generated by the server. Clients cannot generate element IDs when creating a Document or inserting content into an existing Document. When editing, clients can reference and update existing elements.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/notepad/documents",
                query_params={
                    "preview": preview,
                },
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=notepad_models.CreateDocumentRequest(
                    parent_folder_rid=parent_folder_rid,
                    document_name=document_name,
                    content=content,
                ),
                response_type=notepad_models.Document,
                request_timeout=request_timeout,
                throwable_errors={
                    "CreateNotepadDocumentPermissionDenied": notepad_errors.CreateNotepadDocumentPermissionDenied,
                    "CreatePlaceholderNotSupported": notepad_errors.CreatePlaceholderNotSupported,
                    "FolderNotFound": filesystem_errors.FolderNotFound,
                    "InvalidColor": notepad_errors.InvalidColor,
                    "InvalidDisplayName": filesystem_errors.InvalidDisplayName,
                    "InvalidFolder": filesystem_errors.InvalidFolder,
                    "InvalidListItemChecked": notepad_errors.InvalidListItemChecked,
                    "InvalidListItemNestLevel": notepad_errors.InvalidListItemNestLevel,
                    "InvalidListItems": notepad_errors.InvalidListItems,
                    "InvalidUrl": notepad_errors.InvalidUrl,
                    "MissingHyperlinkText": notepad_errors.MissingHyperlinkText,
                    "ObjectNotFound": notepad_errors.ObjectNotFound,
                    "PropertyNotFound": notepad_errors.PropertyNotFound,
                    "ResourceNameAlreadyExists": filesystem_errors.ResourceNameAlreadyExists,
                    "SetElementIdNotSupported": notepad_errors.SetElementIdNotSupported,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def get(
        self,
        document_rid: notepad_models.DocumentRid,
        *,
        include_load_token: typing.Optional[bool] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[notepad_models.GetDocumentResponse]:
        """
        Loads the contents of a Document.

        Elements that this API cannot represent, that cannot be loaded, or that the caller does not have access
        to are returned as "placeholder" elements. Requests made with scoped tokens may return additional
        placeholders.

        Clients should be aware that new Block or Inline subtypes may be added to this endpoint in the future,
        and some elements that are currently returned as placeholders will instead be returned as those new
        subtypes.


        Required scopes: [api:notepad-read]

        :param document_rid:
        :type document_rid: DocumentRid
        :param include_load_token: Whether to include a load token in the response. Only request a load token if you intend to edit the Document afterwards. Defaults to false.
        :type include_load_token: Optional[bool]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[notepad_models.GetDocumentResponse]

        :raises DocumentNotFound: The requested document was not found.
        :raises GetNotepadDocumentPermissionDenied: Could not get the Document.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/notepad/documents/{documentRid}/get",
                query_params={
                    "includeLoadToken": include_load_token,
                    "preview": preview,
                },
                path_params={
                    "documentRid": document_rid,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=notepad_models.GetDocumentResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "DocumentNotFound": notepad_errors.DocumentNotFound,
                    "GetNotepadDocumentPermissionDenied": notepad_errors.GetNotepadDocumentPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _AsyncDocumentClientRaw:
    def __init__(self, client: AsyncDocumentClient) -> None:
        def create(_: notepad_models.Document): ...
        def get(_: notepad_models.GetDocumentResponse): ...

        self.create = core.async_with_raw_response(create, client.create)
        self.get = core.async_with_raw_response(get, client.get)


class _AsyncDocumentClientStreaming:
    def __init__(self, client: AsyncDocumentClient) -> None:
        def create(_: notepad_models.Document): ...
        def get(_: notepad_models.GetDocumentResponse): ...

        self.create = core.async_with_streaming_response(create, client.create)
        self.get = core.async_with_streaming_response(get, client.get)
