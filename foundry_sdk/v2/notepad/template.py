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
from functools import cached_property

import pydantic
import typing_extensions

from foundry_sdk import _core as core
from foundry_sdk import _errors as errors
from foundry_sdk.v2.notepad import errors as notepad_errors
from foundry_sdk.v2.notepad import models as notepad_models


class TemplateClient:
    """
    The API client for the Template Resource.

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

        self.with_streaming_response = _TemplateClientStreaming(self)
        self.with_raw_response = _TemplateClientRaw(self)

    @cached_property
    def GenerationJob(self):
        from foundry_sdk.v2.notepad.generation_job import GenerationJobClient

        return GenerationJobClient(
            auth=self._auth,
            hostname=self._hostname_supplier,
            config=self._config,
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def generate(
        self,
        template_rid: notepad_models.TemplateRid,
        *,
        template_parameters: typing.Dict[
            notepad_models.TemplateParameterName, notepad_models.TemplateParameterValue
        ],
        template_version: typing.Optional[notepad_models.TemplateVersion] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> notepad_models.GenerationJobRid:
        """
        Creates a new GenerationJob. The template generation job will produce new document content by applying
        template parameters to an existing template. If the GenerationJob succeeds, the resulting contents can
        be saved as a new Document or exported to a File.

        The user must have the api:notepad-write scope to create GenerationJobs. Once created a GenerationJob
        is only accessible to the user that created it.


        Required scopes: [api:notepad-write]

        :param template_rid:
        :type template_rid: TemplateRid
        :param template_parameters: The parameters to apply to the template during generation.
        :type template_parameters: Dict[TemplateParameterName, TemplateParameterValue]
        :param template_version: The published version of the template to use. If not provided, the latest published version will be used.
        :type template_version: Optional[TemplateVersion]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: notepad_models.GenerationJobRid

        :raises GenerateTemplatePermissionDenied: Could not generate the Template.
        :raises InvalidGenerationJobTemplateParameter: A template parameter value is invalid (for example, is of the wrong type).
        :raises InvalidGenerationJobTemplateVersion: The provided template version doesn't exist or the template has no published versions.
        :raises InvalidTimezone: The provided timezone is not valid.
        :raises MissingGenerationJobTemplateParameters: One or more template parameters are missing.
        :raises TemplateNotFound: The requested template was not found.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/notepad/templates/{templateRid}/generate",
                query_params={},
                path_params={
                    "templateRid": template_rid,
                },
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=notepad_models.GenerateTemplateRequest(
                    template_version=template_version,
                    template_parameters=template_parameters,
                ),
                response_type=notepad_models.GenerationJobRid,
                request_timeout=request_timeout,
                throwable_errors={
                    "GenerateTemplatePermissionDenied": notepad_errors.GenerateTemplatePermissionDenied,
                    "InvalidGenerationJobTemplateParameter": notepad_errors.InvalidGenerationJobTemplateParameter,
                    "InvalidGenerationJobTemplateVersion": notepad_errors.InvalidGenerationJobTemplateVersion,
                    "InvalidTimezone": notepad_errors.InvalidTimezone,
                    "MissingGenerationJobTemplateParameters": notepad_errors.MissingGenerationJobTemplateParameters,
                    "TemplateNotFound": notepad_errors.TemplateNotFound,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _TemplateClientRaw:
    def __init__(self, client: TemplateClient) -> None:
        def generate(_: notepad_models.GenerationJobRid): ...

        self.generate = core.with_raw_response(generate, client.generate)


class _TemplateClientStreaming:
    def __init__(self, client: TemplateClient) -> None:
        def generate(_: notepad_models.GenerationJobRid): ...

        self.generate = core.with_streaming_response(generate, client.generate)


class AsyncTemplateClient:
    """
    The API client for the Template Resource.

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

        self.with_streaming_response = _AsyncTemplateClientStreaming(self)
        self.with_raw_response = _AsyncTemplateClientRaw(self)

    @cached_property
    def GenerationJob(self):
        from foundry_sdk.v2.notepad.generation_job import AsyncGenerationJobClient

        return AsyncGenerationJobClient(
            auth=self._auth,
            hostname=self._hostname_supplier,
            config=self._config,
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def generate(
        self,
        template_rid: notepad_models.TemplateRid,
        *,
        template_parameters: typing.Dict[
            notepad_models.TemplateParameterName, notepad_models.TemplateParameterValue
        ],
        template_version: typing.Optional[notepad_models.TemplateVersion] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[notepad_models.GenerationJobRid]:
        """
        Creates a new GenerationJob. The template generation job will produce new document content by applying
        template parameters to an existing template. If the GenerationJob succeeds, the resulting contents can
        be saved as a new Document or exported to a File.

        The user must have the api:notepad-write scope to create GenerationJobs. Once created a GenerationJob
        is only accessible to the user that created it.


        Required scopes: [api:notepad-write]

        :param template_rid:
        :type template_rid: TemplateRid
        :param template_parameters: The parameters to apply to the template during generation.
        :type template_parameters: Dict[TemplateParameterName, TemplateParameterValue]
        :param template_version: The published version of the template to use. If not provided, the latest published version will be used.
        :type template_version: Optional[TemplateVersion]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[notepad_models.GenerationJobRid]

        :raises GenerateTemplatePermissionDenied: Could not generate the Template.
        :raises InvalidGenerationJobTemplateParameter: A template parameter value is invalid (for example, is of the wrong type).
        :raises InvalidGenerationJobTemplateVersion: The provided template version doesn't exist or the template has no published versions.
        :raises InvalidTimezone: The provided timezone is not valid.
        :raises MissingGenerationJobTemplateParameters: One or more template parameters are missing.
        :raises TemplateNotFound: The requested template was not found.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/notepad/templates/{templateRid}/generate",
                query_params={},
                path_params={
                    "templateRid": template_rid,
                },
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=notepad_models.GenerateTemplateRequest(
                    template_version=template_version,
                    template_parameters=template_parameters,
                ),
                response_type=notepad_models.GenerationJobRid,
                request_timeout=request_timeout,
                throwable_errors={
                    "GenerateTemplatePermissionDenied": notepad_errors.GenerateTemplatePermissionDenied,
                    "InvalidGenerationJobTemplateParameter": notepad_errors.InvalidGenerationJobTemplateParameter,
                    "InvalidGenerationJobTemplateVersion": notepad_errors.InvalidGenerationJobTemplateVersion,
                    "InvalidTimezone": notepad_errors.InvalidTimezone,
                    "MissingGenerationJobTemplateParameters": notepad_errors.MissingGenerationJobTemplateParameters,
                    "TemplateNotFound": notepad_errors.TemplateNotFound,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _AsyncTemplateClientRaw:
    def __init__(self, client: AsyncTemplateClient) -> None:
        def generate(_: notepad_models.GenerationJobRid): ...

        self.generate = core.async_with_raw_response(generate, client.generate)


class _AsyncTemplateClientStreaming:
    def __init__(self, client: AsyncTemplateClient) -> None:
        def generate(_: notepad_models.GenerationJobRid): ...

        self.generate = core.async_with_streaming_response(generate, client.generate)
