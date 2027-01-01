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


class AgentSessionClient:
    """
    The API client for the AgentSession Resource.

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

        self.with_streaming_response = _AgentSessionClientStreaming(self)
        self.with_raw_response = _AgentSessionClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def create(
        self,
        *,
        agent: agents_models.AgentIdentifier,
        agent_version: agents_models.AgentVersion,
        arguments: typing.Dict[
            agents_models.ArgumentName, typing.Optional[agents_models.JsonValue]
        ],
        preview: typing.Optional[core_models.PreviewMode] = None,
        scenario_rid: typing.Optional[agents_models.ScenarioRid] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> agents_models.AgentSession:
        """
        Create a session for the specified Agent version. Creating a session runs Agent logic and may modify
        platform data.


        Required scopes: [api:agents-write]

        :param agent:
        :type agent: AgentIdentifier
        :param agent_version: The Agent version the session was created for.
        :type agent_version: AgentVersion
        :param arguments: Values for the creation arguments.  A missing key is treated as as `undefined`. A present key with an empty value is treated as `null`.
        :type arguments: Dict[ArgumentName, Optional[JsonValue]]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param scenario_rid: The resource identifier of an ontology scenario to execute the Agent session in. If omitted, no explicit scenario is used.
        :type scenario_rid: Optional[ScenarioRid]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: agents_models.AgentSession

        :raises AgentDefinitionNotFound: The given Agent could not be found.
        :raises AgentDefinitionVersionNotFound: The given AgentDefinitionVersion could not be found.
        :raises CreateAgentSessionFailed: The Agent session could not be started.
        :raises CreateAgentSessionPermissionDenied: Could not create the AgentSession.
        :raises OntologyNotFound: The requested Ontology is not found, or the client token does not have access to it.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/agents/agentSessions",
                query_params={
                    "preview": preview,
                },
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=agents_models.CreateAgentSessionRequest(
                    agent=agent,
                    arguments=arguments,
                    scenario_rid=scenario_rid,
                    agent_version=agent_version,
                ),
                response_type=agents_models.AgentSession,
                request_timeout=request_timeout,
                throwable_errors={
                    "AgentDefinitionNotFound": agents_errors.AgentDefinitionNotFound,
                    "AgentDefinitionVersionNotFound": agents_errors.AgentDefinitionVersionNotFound,
                    "CreateAgentSessionFailed": agents_errors.CreateAgentSessionFailed,
                    "CreateAgentSessionPermissionDenied": agents_errors.CreateAgentSessionPermissionDenied,
                    "OntologyNotFound": ontologies_errors.OntologyNotFound,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def get(
        self,
        agent_session_id: agents_models.SessionId,
        *,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> agents_models.AgentSession:
        """
        Get the metadata of an Agent session.

        Required scopes: [api:agents-read]

        :param agent_session_id:
        :type agent_session_id: SessionId
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: agents_models.AgentSession

        :raises AgentSessionNotFound: The given AgentSession could not be found.
        :raises UnsupportedAgent: The Agent is not supported by this API.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/agents/agentSessions/{agentSessionId}",
                query_params={
                    "preview": preview,
                },
                path_params={
                    "agentSessionId": agent_session_id,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=agents_models.AgentSession,
                request_timeout=request_timeout,
                throwable_errors={
                    "AgentSessionNotFound": agents_errors.AgentSessionNotFound,
                    "UnsupportedAgent": agents_errors.UnsupportedAgent,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def get_session_state(
        self,
        agent_session_id: agents_models.SessionId,
        *,
        consistency_key: typing.Optional[agents_models.ConsistencyKey] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> agents_models.GetStateResponse:
        """
        Get the state of an Agent session.

        Required scopes: [api:agents-read]

        :param agent_session_id:
        :type agent_session_id: SessionId
        :param consistency_key: The minimum session state the response must include. If the requested state is not yet available, the result is `behind`. When omitted, the API returns the latest session state available to the server.
        :type consistency_key: Optional[ConsistencyKey]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: agents_models.GetStateResponse

        :raises AgentSessionNotFound: The given AgentSession could not be found.
        :raises GetSessionStatePermissionDenied: Could not getSessionState the AgentSession.
        :raises InvalidConsistencyKey: The provided consistency key does not match the expected format.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/agents/agentSessions/{agentSessionId}/getSessionState",
                query_params={
                    "consistencyKey": consistency_key,
                    "preview": preview,
                },
                path_params={
                    "agentSessionId": agent_session_id,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=agents_models.GetStateResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "AgentSessionNotFound": agents_errors.AgentSessionNotFound,
                    "GetSessionStatePermissionDenied": agents_errors.GetSessionStatePermissionDenied,
                    "InvalidConsistencyKey": agents_errors.InvalidConsistencyKey,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def send_event(
        self,
        agent_session_id: agents_models.SessionId,
        *,
        event: agents_models.Event,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> agents_models.SendEventResponse:
        """
        Send an event to the specified Agent session. Handling an event runs Agent logic and may modify platform data. An
        `accepted` result confirms that the event was accepted for handling. Retry a `sessionNotReady` result after a short delay.


        Required scopes: [api:agents-write]

        :param agent_session_id:
        :type agent_session_id: SessionId
        :param event:
        :type event: Event
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: agents_models.SendEventResponse

        :raises AgentSessionNotFound: The given AgentSession could not be found.
        :raises SendEventPermissionDenied: Could not sendEvent the AgentSession.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/agents/agentSessions/{agentSessionId}/sendEvent",
                query_params={
                    "preview": preview,
                },
                path_params={
                    "agentSessionId": agent_session_id,
                },
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=agents_models.SendEventRequest(
                    event=event,
                ),
                response_type=agents_models.SendEventResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "AgentSessionNotFound": agents_errors.AgentSessionNotFound,
                    "SendEventPermissionDenied": agents_errors.SendEventPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _AgentSessionClientRaw:
    def __init__(self, client: AgentSessionClient) -> None:
        def create(_: agents_models.AgentSession): ...
        def get(_: agents_models.AgentSession): ...
        def get_session_state(_: agents_models.GetStateResponse): ...
        def send_event(_: agents_models.SendEventResponse): ...

        self.create = core.with_raw_response(create, client.create)
        self.get = core.with_raw_response(get, client.get)
        self.get_session_state = core.with_raw_response(get_session_state, client.get_session_state)
        self.send_event = core.with_raw_response(send_event, client.send_event)


class _AgentSessionClientStreaming:
    def __init__(self, client: AgentSessionClient) -> None:
        def create(_: agents_models.AgentSession): ...
        def get(_: agents_models.AgentSession): ...
        def get_session_state(_: agents_models.GetStateResponse): ...
        def send_event(_: agents_models.SendEventResponse): ...

        self.create = core.with_streaming_response(create, client.create)
        self.get = core.with_streaming_response(get, client.get)
        self.get_session_state = core.with_streaming_response(
            get_session_state, client.get_session_state
        )
        self.send_event = core.with_streaming_response(send_event, client.send_event)


class AsyncAgentSessionClient:
    """
    The API client for the AgentSession Resource.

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

        self.with_streaming_response = _AsyncAgentSessionClientStreaming(self)
        self.with_raw_response = _AsyncAgentSessionClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def create(
        self,
        *,
        agent: agents_models.AgentIdentifier,
        agent_version: agents_models.AgentVersion,
        arguments: typing.Dict[
            agents_models.ArgumentName, typing.Optional[agents_models.JsonValue]
        ],
        preview: typing.Optional[core_models.PreviewMode] = None,
        scenario_rid: typing.Optional[agents_models.ScenarioRid] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[agents_models.AgentSession]:
        """
        Create a session for the specified Agent version. Creating a session runs Agent logic and may modify
        platform data.


        Required scopes: [api:agents-write]

        :param agent:
        :type agent: AgentIdentifier
        :param agent_version: The Agent version the session was created for.
        :type agent_version: AgentVersion
        :param arguments: Values for the creation arguments.  A missing key is treated as as `undefined`. A present key with an empty value is treated as `null`.
        :type arguments: Dict[ArgumentName, Optional[JsonValue]]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param scenario_rid: The resource identifier of an ontology scenario to execute the Agent session in. If omitted, no explicit scenario is used.
        :type scenario_rid: Optional[ScenarioRid]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[agents_models.AgentSession]

        :raises AgentDefinitionNotFound: The given Agent could not be found.
        :raises AgentDefinitionVersionNotFound: The given AgentDefinitionVersion could not be found.
        :raises CreateAgentSessionFailed: The Agent session could not be started.
        :raises CreateAgentSessionPermissionDenied: Could not create the AgentSession.
        :raises OntologyNotFound: The requested Ontology is not found, or the client token does not have access to it.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/agents/agentSessions",
                query_params={
                    "preview": preview,
                },
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=agents_models.CreateAgentSessionRequest(
                    agent=agent,
                    arguments=arguments,
                    scenario_rid=scenario_rid,
                    agent_version=agent_version,
                ),
                response_type=agents_models.AgentSession,
                request_timeout=request_timeout,
                throwable_errors={
                    "AgentDefinitionNotFound": agents_errors.AgentDefinitionNotFound,
                    "AgentDefinitionVersionNotFound": agents_errors.AgentDefinitionVersionNotFound,
                    "CreateAgentSessionFailed": agents_errors.CreateAgentSessionFailed,
                    "CreateAgentSessionPermissionDenied": agents_errors.CreateAgentSessionPermissionDenied,
                    "OntologyNotFound": ontologies_errors.OntologyNotFound,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def get(
        self,
        agent_session_id: agents_models.SessionId,
        *,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[agents_models.AgentSession]:
        """
        Get the metadata of an Agent session.

        Required scopes: [api:agents-read]

        :param agent_session_id:
        :type agent_session_id: SessionId
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[agents_models.AgentSession]

        :raises AgentSessionNotFound: The given AgentSession could not be found.
        :raises UnsupportedAgent: The Agent is not supported by this API.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/agents/agentSessions/{agentSessionId}",
                query_params={
                    "preview": preview,
                },
                path_params={
                    "agentSessionId": agent_session_id,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=agents_models.AgentSession,
                request_timeout=request_timeout,
                throwable_errors={
                    "AgentSessionNotFound": agents_errors.AgentSessionNotFound,
                    "UnsupportedAgent": agents_errors.UnsupportedAgent,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def get_session_state(
        self,
        agent_session_id: agents_models.SessionId,
        *,
        consistency_key: typing.Optional[agents_models.ConsistencyKey] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[agents_models.GetStateResponse]:
        """
        Get the state of an Agent session.

        Required scopes: [api:agents-read]

        :param agent_session_id:
        :type agent_session_id: SessionId
        :param consistency_key: The minimum session state the response must include. If the requested state is not yet available, the result is `behind`. When omitted, the API returns the latest session state available to the server.
        :type consistency_key: Optional[ConsistencyKey]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[agents_models.GetStateResponse]

        :raises AgentSessionNotFound: The given AgentSession could not be found.
        :raises GetSessionStatePermissionDenied: Could not getSessionState the AgentSession.
        :raises InvalidConsistencyKey: The provided consistency key does not match the expected format.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/agents/agentSessions/{agentSessionId}/getSessionState",
                query_params={
                    "consistencyKey": consistency_key,
                    "preview": preview,
                },
                path_params={
                    "agentSessionId": agent_session_id,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=agents_models.GetStateResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "AgentSessionNotFound": agents_errors.AgentSessionNotFound,
                    "GetSessionStatePermissionDenied": agents_errors.GetSessionStatePermissionDenied,
                    "InvalidConsistencyKey": agents_errors.InvalidConsistencyKey,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def send_event(
        self,
        agent_session_id: agents_models.SessionId,
        *,
        event: agents_models.Event,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[agents_models.SendEventResponse]:
        """
        Send an event to the specified Agent session. Handling an event runs Agent logic and may modify platform data. An
        `accepted` result confirms that the event was accepted for handling. Retry a `sessionNotReady` result after a short delay.


        Required scopes: [api:agents-write]

        :param agent_session_id:
        :type agent_session_id: SessionId
        :param event:
        :type event: Event
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[agents_models.SendEventResponse]

        :raises AgentSessionNotFound: The given AgentSession could not be found.
        :raises SendEventPermissionDenied: Could not sendEvent the AgentSession.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/agents/agentSessions/{agentSessionId}/sendEvent",
                query_params={
                    "preview": preview,
                },
                path_params={
                    "agentSessionId": agent_session_id,
                },
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=agents_models.SendEventRequest(
                    event=event,
                ),
                response_type=agents_models.SendEventResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "AgentSessionNotFound": agents_errors.AgentSessionNotFound,
                    "SendEventPermissionDenied": agents_errors.SendEventPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _AsyncAgentSessionClientRaw:
    def __init__(self, client: AsyncAgentSessionClient) -> None:
        def create(_: agents_models.AgentSession): ...
        def get(_: agents_models.AgentSession): ...
        def get_session_state(_: agents_models.GetStateResponse): ...
        def send_event(_: agents_models.SendEventResponse): ...

        self.create = core.async_with_raw_response(create, client.create)
        self.get = core.async_with_raw_response(get, client.get)
        self.get_session_state = core.async_with_raw_response(
            get_session_state, client.get_session_state
        )
        self.send_event = core.async_with_raw_response(send_event, client.send_event)


class _AsyncAgentSessionClientStreaming:
    def __init__(self, client: AsyncAgentSessionClient) -> None:
        def create(_: agents_models.AgentSession): ...
        def get(_: agents_models.AgentSession): ...
        def get_session_state(_: agents_models.GetStateResponse): ...
        def send_event(_: agents_models.SendEventResponse): ...

        self.create = core.async_with_streaming_response(create, client.create)
        self.get = core.async_with_streaming_response(get, client.get)
        self.get_session_state = core.async_with_streaming_response(
            get_session_state, client.get_session_state
        )
        self.send_event = core.async_with_streaming_response(send_event, client.send_event)
