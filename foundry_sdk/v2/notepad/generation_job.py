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
from foundry_sdk.v2.filesystem import errors as filesystem_errors
from foundry_sdk.v2.filesystem import models as filesystem_models
from foundry_sdk.v2.notepad import errors as notepad_errors
from foundry_sdk.v2.notepad import models as notepad_models


class GenerationJobClient:
    """
    The API client for the GenerationJob Resource.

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

        self.with_streaming_response = _GenerationJobClientStreaming(self)
        self.with_raw_response = _GenerationJobClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def get(
        self,
        template_rid: notepad_models.TemplateRid,
        generation_job_rid: notepad_models.GenerationJobRid,
        *,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> notepad_models.GenerationJob:
        """
        Load an existing GenerationJob. This is used to monitor job progress.


        Required scopes: [api:notepad-write]

        :param template_rid:
        :type template_rid: TemplateRid
        :param generation_job_rid:
        :type generation_job_rid: GenerationJobRid
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: notepad_models.GenerationJob

        :raises GenerationJobNotFound: The given GenerationJob could not be found.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/notepad/templates/{templateRid}/generationJobs/{generationJobRid}",
                query_params={},
                path_params={
                    "templateRid": template_rid,
                    "generationJobRid": generation_job_rid,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=notepad_models.GenerationJob,
                request_timeout=request_timeout,
                throwable_errors={
                    "GenerationJobNotFound": notepad_errors.GenerationJobNotFound,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def save_document(
        self,
        template_rid: notepad_models.TemplateRid,
        generation_job_rid: notepad_models.GenerationJobRid,
        *,
        parent_folder_rid: filesystem_models.FolderRid,
        document_name: typing.Optional[str] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> notepad_models.SaveDocumentResponse:
        """
        Save generated content as a new notepad document. This is only possible if the GenerationJob succeeded.


        Required scopes: [api:notepad-write]

        :param template_rid:
        :type template_rid: TemplateRid
        :param generation_job_rid:
        :type generation_job_rid: GenerationJobRid
        :param parent_folder_rid: The parent folder to save the document in.
        :type parent_folder_rid: FolderRid
        :param document_name: The name of the document to save. If not provided, a name will be generated.
        :type document_name: Optional[str]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: notepad_models.SaveDocumentResponse

        :raises FolderNotFound: The given Folder could not be found.
        :raises GenerationJobStatusFailed: The operation cannot be completed because the generation job has failed status.
        :raises GenerationJobStatusRunning: The operation cannot be completed because the generation job has running status.
        :raises InvalidDisplayName: The display name of a resource should not be exactly `.` or `..`, contain a forward slash `/` and must be less than or equal to 700 characters.
        :raises InvalidFolder: The given resource is not a Folder.
        :raises ResourceNameAlreadyExists: The provided resource name is already in use by another resource in the same folder.
        :raises SaveDocumentGenerationJobPermissionDenied: Could not saveDocument the GenerationJob.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/notepad/templates/{templateRid}/generationJobs/{generationJobRid}/saveDocument",
                query_params={},
                path_params={
                    "templateRid": template_rid,
                    "generationJobRid": generation_job_rid,
                },
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=notepad_models.SaveDocumentGenerationJobRequest(
                    document_name=document_name,
                    parent_folder_rid=parent_folder_rid,
                ),
                response_type=notepad_models.SaveDocumentResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "FolderNotFound": filesystem_errors.FolderNotFound,
                    "GenerationJobStatusFailed": notepad_errors.GenerationJobStatusFailed,
                    "GenerationJobStatusRunning": notepad_errors.GenerationJobStatusRunning,
                    "InvalidDisplayName": filesystem_errors.InvalidDisplayName,
                    "InvalidFolder": filesystem_errors.InvalidFolder,
                    "ResourceNameAlreadyExists": filesystem_errors.ResourceNameAlreadyExists,
                    "SaveDocumentGenerationJobPermissionDenied": notepad_errors.SaveDocumentGenerationJobPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _GenerationJobClientRaw:
    def __init__(self, client: GenerationJobClient) -> None:
        def get(_: notepad_models.GenerationJob): ...
        def save_document(_: notepad_models.SaveDocumentResponse): ...

        self.get = core.with_raw_response(get, client.get)
        self.save_document = core.with_raw_response(save_document, client.save_document)


class _GenerationJobClientStreaming:
    def __init__(self, client: GenerationJobClient) -> None:
        def get(_: notepad_models.GenerationJob): ...
        def save_document(_: notepad_models.SaveDocumentResponse): ...

        self.get = core.with_streaming_response(get, client.get)
        self.save_document = core.with_streaming_response(save_document, client.save_document)


class AsyncGenerationJobClient:
    """
    The API client for the GenerationJob Resource.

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

        self.with_streaming_response = _AsyncGenerationJobClientStreaming(self)
        self.with_raw_response = _AsyncGenerationJobClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def get(
        self,
        template_rid: notepad_models.TemplateRid,
        generation_job_rid: notepad_models.GenerationJobRid,
        *,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[notepad_models.GenerationJob]:
        """
        Load an existing GenerationJob. This is used to monitor job progress.


        Required scopes: [api:notepad-write]

        :param template_rid:
        :type template_rid: TemplateRid
        :param generation_job_rid:
        :type generation_job_rid: GenerationJobRid
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[notepad_models.GenerationJob]

        :raises GenerationJobNotFound: The given GenerationJob could not be found.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/notepad/templates/{templateRid}/generationJobs/{generationJobRid}",
                query_params={},
                path_params={
                    "templateRid": template_rid,
                    "generationJobRid": generation_job_rid,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=notepad_models.GenerationJob,
                request_timeout=request_timeout,
                throwable_errors={
                    "GenerationJobNotFound": notepad_errors.GenerationJobNotFound,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def save_document(
        self,
        template_rid: notepad_models.TemplateRid,
        generation_job_rid: notepad_models.GenerationJobRid,
        *,
        parent_folder_rid: filesystem_models.FolderRid,
        document_name: typing.Optional[str] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[notepad_models.SaveDocumentResponse]:
        """
        Save generated content as a new notepad document. This is only possible if the GenerationJob succeeded.


        Required scopes: [api:notepad-write]

        :param template_rid:
        :type template_rid: TemplateRid
        :param generation_job_rid:
        :type generation_job_rid: GenerationJobRid
        :param parent_folder_rid: The parent folder to save the document in.
        :type parent_folder_rid: FolderRid
        :param document_name: The name of the document to save. If not provided, a name will be generated.
        :type document_name: Optional[str]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[notepad_models.SaveDocumentResponse]

        :raises FolderNotFound: The given Folder could not be found.
        :raises GenerationJobStatusFailed: The operation cannot be completed because the generation job has failed status.
        :raises GenerationJobStatusRunning: The operation cannot be completed because the generation job has running status.
        :raises InvalidDisplayName: The display name of a resource should not be exactly `.` or `..`, contain a forward slash `/` and must be less than or equal to 700 characters.
        :raises InvalidFolder: The given resource is not a Folder.
        :raises ResourceNameAlreadyExists: The provided resource name is already in use by another resource in the same folder.
        :raises SaveDocumentGenerationJobPermissionDenied: Could not saveDocument the GenerationJob.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/notepad/templates/{templateRid}/generationJobs/{generationJobRid}/saveDocument",
                query_params={},
                path_params={
                    "templateRid": template_rid,
                    "generationJobRid": generation_job_rid,
                },
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=notepad_models.SaveDocumentGenerationJobRequest(
                    document_name=document_name,
                    parent_folder_rid=parent_folder_rid,
                ),
                response_type=notepad_models.SaveDocumentResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "FolderNotFound": filesystem_errors.FolderNotFound,
                    "GenerationJobStatusFailed": notepad_errors.GenerationJobStatusFailed,
                    "GenerationJobStatusRunning": notepad_errors.GenerationJobStatusRunning,
                    "InvalidDisplayName": filesystem_errors.InvalidDisplayName,
                    "InvalidFolder": filesystem_errors.InvalidFolder,
                    "ResourceNameAlreadyExists": filesystem_errors.ResourceNameAlreadyExists,
                    "SaveDocumentGenerationJobPermissionDenied": notepad_errors.SaveDocumentGenerationJobPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _AsyncGenerationJobClientRaw:
    def __init__(self, client: AsyncGenerationJobClient) -> None:
        def get(_: notepad_models.GenerationJob): ...
        def save_document(_: notepad_models.SaveDocumentResponse): ...

        self.get = core.async_with_raw_response(get, client.get)
        self.save_document = core.async_with_raw_response(save_document, client.save_document)


class _AsyncGenerationJobClientStreaming:
    def __init__(self, client: AsyncGenerationJobClient) -> None:
        def get(_: notepad_models.GenerationJob): ...
        def save_document(_: notepad_models.SaveDocumentResponse): ...

        self.get = core.async_with_streaming_response(get, client.get)
        self.save_document = core.async_with_streaming_response(save_document, client.save_document)
