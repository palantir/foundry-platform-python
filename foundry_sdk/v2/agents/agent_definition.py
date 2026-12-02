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


class AgentDefinitionClient:
    """
    The API client for the AgentDefinition Resource.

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

        self.with_streaming_response = _AgentDefinitionClientStreaming(self)
        self.with_raw_response = _AgentDefinitionClientRaw(self)

    @cached_property
    def Version(self):
        from foundry_sdk.v2.agents.agent_definition_version import (
            AgentDefinitionVersionClient,
        )  # NOQA

        return AgentDefinitionVersionClient(
            auth=self._auth,
            hostname=self._hostname_supplier,
            config=self._config,
        )


class _AgentDefinitionClientRaw:
    def __init__(self, client: AgentDefinitionClient) -> None:
        pass


class _AgentDefinitionClientStreaming:
    def __init__(self, client: AgentDefinitionClient) -> None:
        pass


class AsyncAgentDefinitionClient:
    """
    The API client for the AgentDefinition Resource.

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

        self.with_streaming_response = _AsyncAgentDefinitionClientStreaming(self)
        self.with_raw_response = _AsyncAgentDefinitionClientRaw(self)

    @cached_property
    def Version(self):
        from foundry_sdk.v2.agents.agent_definition_version import (
            AsyncAgentDefinitionVersionClient,
        )  # NOQA

        return AsyncAgentDefinitionVersionClient(
            auth=self._auth,
            hostname=self._hostname_supplier,
            config=self._config,
        )


class _AsyncAgentDefinitionClientRaw:
    def __init__(self, client: AsyncAgentDefinitionClient) -> None:
        pass


class _AsyncAgentDefinitionClientStreaming:
    def __init__(self, client: AsyncAgentDefinitionClient) -> None:
        pass
