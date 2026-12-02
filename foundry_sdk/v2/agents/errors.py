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
from dataclasses import dataclass

import typing_extensions

from foundry_sdk import _errors as errors
from foundry_sdk.v2.agents import models as agents_models
from foundry_sdk.v2.ontologies import models as ontologies_models


class AgentDefinitionNotFoundParameters(typing_extensions.TypedDict):
    """The given Agent could not be found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    agentDefinitionApiName: agents_models.AgentApiName


@dataclass
class AgentDefinitionNotFound(errors.NotFoundError):
    name: typing.Literal["AgentDefinitionNotFound"]
    parameters: AgentDefinitionNotFoundParameters
    error_instance_id: str


class AgentDefinitionVersionNotFoundParameters(typing_extensions.TypedDict):
    """The given AgentDefinitionVersion could not be found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    agentDefinitionVersionVersion: agents_models.AgentVersion
    agentDefinitionApiName: agents_models.AgentApiName


@dataclass
class AgentDefinitionVersionNotFound(errors.NotFoundError):
    name: typing.Literal["AgentDefinitionVersionNotFound"]
    parameters: AgentDefinitionVersionNotFoundParameters
    error_instance_id: str


class AgentSessionNotFoundParameters(typing_extensions.TypedDict):
    """The given AgentSession could not be found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    agentSessionId: agents_models.SessionId


@dataclass
class AgentSessionNotFound(errors.NotFoundError):
    name: typing.Literal["AgentSessionNotFound"]
    parameters: AgentSessionNotFoundParameters
    error_instance_id: str


class CreateAgentSessionFailedParameters(typing_extensions.TypedDict):
    """The Agent session could not be started."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    ontology: ontologies_models.OntologyIdentifier
    agentApiName: agents_models.AgentApiName
    agentVersion: agents_models.AgentVersion


@dataclass
class CreateAgentSessionFailed(errors.InternalServerError):
    name: typing.Literal["CreateAgentSessionFailed"]
    parameters: CreateAgentSessionFailedParameters
    error_instance_id: str


class CreateAgentSessionPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not create the AgentSession."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class CreateAgentSessionPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["CreateAgentSessionPermissionDenied"]
    parameters: CreateAgentSessionPermissionDeniedParameters
    error_instance_id: str


class GetSessionStatePermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not getSessionState the AgentSession."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    agentSessionId: agents_models.SessionId


@dataclass
class GetSessionStatePermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["GetSessionStatePermissionDenied"]
    parameters: GetSessionStatePermissionDeniedParameters
    error_instance_id: str


class InvalidConsistencyKeyParameters(typing_extensions.TypedDict):
    """The provided consistency key does not match the expected format."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    consistencyKey: agents_models.ConsistencyKey


@dataclass
class InvalidConsistencyKey(errors.BadRequestError):
    name: typing.Literal["InvalidConsistencyKey"]
    parameters: InvalidConsistencyKeyParameters
    error_instance_id: str


class SendEventPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not sendEvent the AgentSession."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    agentSessionId: agents_models.SessionId


@dataclass
class SendEventPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["SendEventPermissionDenied"]
    parameters: SendEventPermissionDeniedParameters
    error_instance_id: str


class UnsupportedAgentParameters(typing_extensions.TypedDict):
    """The Agent is not supported by this API."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class UnsupportedAgent(errors.BadRequestError):
    name: typing.Literal["UnsupportedAgent"]
    parameters: UnsupportedAgentParameters
    error_instance_id: str


class UnsupportedDataTypeParameters(typing_extensions.TypedDict):
    """The Agent definition version contains a data type that is not supported by this API."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    dataType: str


@dataclass
class UnsupportedDataType(errors.BadRequestError):
    name: typing.Literal["UnsupportedDataType"]
    parameters: UnsupportedDataTypeParameters
    error_instance_id: str


__all__ = [
    "AgentDefinitionNotFound",
    "AgentDefinitionVersionNotFound",
    "AgentSessionNotFound",
    "CreateAgentSessionFailed",
    "CreateAgentSessionPermissionDenied",
    "GetSessionStatePermissionDenied",
    "InvalidConsistencyKey",
    "SendEventPermissionDenied",
    "UnsupportedAgent",
    "UnsupportedDataType",
]
