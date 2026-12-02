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
from foundry_sdk.v2.agents import errors as agents_errors
from foundry_sdk.v2.agents import models as agents_models
from foundry_sdk.v2.core import models as core_models
from foundry_sdk.v2.ontologies import errors as ontologies_errors
from foundry_sdk.v2.ontologies import models as ontologies_models


class AgentDefinitionVersionClient:
    """
    The API client for the AgentDefinitionVersion Resource.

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

        self.with_streaming_response = _AgentDefinitionVersionClientStreaming(self)
        self.with_raw_response = _AgentDefinitionVersionClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def get(
        self,
        agent_definition_api_name: agents_models.AgentApiName,
        agent_definition_version_version: agents_models.AgentVersion,
        *,
        ontology: ontologies_models.OntologyIdentifier,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> agents_models.AgentDefinitionVersion:
        """
        Get the AgentDefinitionVersion with the specified version.

        Required scopes: [api:agents-read]

        :param agent_definition_api_name:
        :type agent_definition_api_name: AgentApiName
        :param agent_definition_version_version:
        :type agent_definition_version_version: AgentVersion
        :param ontology:
        :type ontology: OntologyIdentifier
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: agents_models.AgentDefinitionVersion

        :raises AgentDefinitionNotFound: The given Agent could not be found.
        :raises AgentDefinitionVersionNotFound: The given AgentDefinitionVersion could not be found.
        :raises ObjectTypeNotFound: The requested object type is not found, or the client token does not have access to it.
        :raises OntologyNotFound: The requested Ontology is not found, or the client token does not have access to it.
        :raises UnsupportedDataType: The Agent definition version contains a data type that is not supported by this API.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/agents/agentDefinitions/{agentDefinitionApiName}/versions/{agentDefinitionVersionVersion}",
                query_params={
                    "ontology": ontology,
                    "preview": preview,
                },
                path_params={
                    "agentDefinitionApiName": agent_definition_api_name,
                    "agentDefinitionVersionVersion": agent_definition_version_version,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=agents_models.AgentDefinitionVersion,
                request_timeout=request_timeout,
                throwable_errors={
                    "AgentDefinitionNotFound": agents_errors.AgentDefinitionNotFound,
                    "AgentDefinitionVersionNotFound": agents_errors.AgentDefinitionVersionNotFound,
                    "ObjectTypeNotFound": ontologies_errors.ObjectTypeNotFound,
                    "OntologyNotFound": ontologies_errors.OntologyNotFound,
                    "UnsupportedDataType": agents_errors.UnsupportedDataType,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _AgentDefinitionVersionClientRaw:
    def __init__(self, client: AgentDefinitionVersionClient) -> None:
        def get(_: agents_models.AgentDefinitionVersion): ...

        self.get = core.with_raw_response(get, client.get)


class _AgentDefinitionVersionClientStreaming:
    def __init__(self, client: AgentDefinitionVersionClient) -> None:
        def get(_: agents_models.AgentDefinitionVersion): ...

        self.get = core.with_streaming_response(get, client.get)


class AsyncAgentDefinitionVersionClient:
    """
    The API client for the AgentDefinitionVersion Resource.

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

        self.with_streaming_response = _AsyncAgentDefinitionVersionClientStreaming(self)
        self.with_raw_response = _AsyncAgentDefinitionVersionClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def get(
        self,
        agent_definition_api_name: agents_models.AgentApiName,
        agent_definition_version_version: agents_models.AgentVersion,
        *,
        ontology: ontologies_models.OntologyIdentifier,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[agents_models.AgentDefinitionVersion]:
        """
        Get the AgentDefinitionVersion with the specified version.

        Required scopes: [api:agents-read]

        :param agent_definition_api_name:
        :type agent_definition_api_name: AgentApiName
        :param agent_definition_version_version:
        :type agent_definition_version_version: AgentVersion
        :param ontology:
        :type ontology: OntologyIdentifier
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[agents_models.AgentDefinitionVersion]

        :raises AgentDefinitionNotFound: The given Agent could not be found.
        :raises AgentDefinitionVersionNotFound: The given AgentDefinitionVersion could not be found.
        :raises ObjectTypeNotFound: The requested object type is not found, or the client token does not have access to it.
        :raises OntologyNotFound: The requested Ontology is not found, or the client token does not have access to it.
        :raises UnsupportedDataType: The Agent definition version contains a data type that is not supported by this API.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/agents/agentDefinitions/{agentDefinitionApiName}/versions/{agentDefinitionVersionVersion}",
                query_params={
                    "ontology": ontology,
                    "preview": preview,
                },
                path_params={
                    "agentDefinitionApiName": agent_definition_api_name,
                    "agentDefinitionVersionVersion": agent_definition_version_version,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=agents_models.AgentDefinitionVersion,
                request_timeout=request_timeout,
                throwable_errors={
                    "AgentDefinitionNotFound": agents_errors.AgentDefinitionNotFound,
                    "AgentDefinitionVersionNotFound": agents_errors.AgentDefinitionVersionNotFound,
                    "ObjectTypeNotFound": ontologies_errors.ObjectTypeNotFound,
                    "OntologyNotFound": ontologies_errors.OntologyNotFound,
                    "UnsupportedDataType": agents_errors.UnsupportedDataType,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _AsyncAgentDefinitionVersionClientRaw:
    def __init__(self, client: AsyncAgentDefinitionVersionClient) -> None:
        def get(_: agents_models.AgentDefinitionVersion): ...

        self.get = core.async_with_raw_response(get, client.get)


class _AsyncAgentDefinitionVersionClientStreaming:
    def __init__(self, client: AsyncAgentDefinitionVersionClient) -> None:
        def get(_: agents_models.AgentDefinitionVersion): ...

        self.get = core.async_with_streaming_response(get, client.get)
