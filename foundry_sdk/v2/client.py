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

from foundry_sdk import _core as core
from foundry_sdk._core.client_init_helpers import create_hostname_supplier
from foundry_sdk._core.client_init_helpers import (
    get_user_token_auth_from_context_or_environment_vars,
)  # NOQA


class FoundryClient:
    """
    The Foundry V2 API client.

    :param auth: Required. Your auth configuration.
    :param hostname: Required. Your Foundry hostname (for example, "myfoundry.palantirfoundry.com"). This can also include your API gateway service URI.
    :param config: Optionally specify the configuration for the HTTP session.
    """

    def __init__(
        self,
        auth: typing.Optional[core.Auth] = None,
        hostname: typing.Optional[str] = None,
        config: typing.Optional[core.Config] = None,
    ):
        if auth is None:
            auth = get_user_token_auth_from_context_or_environment_vars()

        hostname_supplier = create_hostname_supplier(hostname, config)

        from foundry_sdk.v2.admin._client import AdminClient
        from foundry_sdk.v2.agents._client import AgentsClient
        from foundry_sdk.v2.aip_agents._client import AipAgentsClient
        from foundry_sdk.v2.audit._client import AuditClient
        from foundry_sdk.v2.checkpoints._client import CheckpointsClient
        from foundry_sdk.v2.comments._client import CommentsClient
        from foundry_sdk.v2.connectivity._client import ConnectivityClient
        from foundry_sdk.v2.data_health._client import DataHealthClient
        from foundry_sdk.v2.datasets._client import DatasetsClient
        from foundry_sdk.v2.filesystem._client import FilesystemClient
        from foundry_sdk.v2.functions._client import FunctionsClient
        from foundry_sdk.v2.language_models._client import LanguageModelsClient
        from foundry_sdk.v2.media_sets._client import MediaSetsClient
        from foundry_sdk.v2.models._client import ModelsClient
        from foundry_sdk.v2.notepad._client import NotepadClient
        from foundry_sdk.v2.observability._client import ObservabilityClient
        from foundry_sdk.v2.ontologies._client import OntologiesClient
        from foundry_sdk.v2.orchestration._client import OrchestrationClient
        from foundry_sdk.v2.sql_queries._client import SqlQueriesClient
        from foundry_sdk.v2.streams._client import StreamsClient
        from foundry_sdk.v2.third_party_applications._client import (
            ThirdPartyApplicationsClient,
        )  # NOQA
        from foundry_sdk.v2.widgets._client import WidgetsClient

        self.admin = AdminClient(auth=auth, hostname=hostname_supplier, config=config)
        self.agents = AgentsClient(auth=auth, hostname=hostname_supplier, config=config)
        self.aip_agents = AipAgentsClient(auth=auth, hostname=hostname_supplier, config=config)
        self.audit = AuditClient(auth=auth, hostname=hostname_supplier, config=config)
        self.checkpoints = CheckpointsClient(auth=auth, hostname=hostname_supplier, config=config)
        self.comments = CommentsClient(auth=auth, hostname=hostname_supplier, config=config)
        self.connectivity = ConnectivityClient(auth=auth, hostname=hostname_supplier, config=config)
        self.data_health = DataHealthClient(auth=auth, hostname=hostname_supplier, config=config)
        self.datasets = DatasetsClient(auth=auth, hostname=hostname_supplier, config=config)
        self.filesystem = FilesystemClient(auth=auth, hostname=hostname_supplier, config=config)
        self.functions = FunctionsClient(auth=auth, hostname=hostname_supplier, config=config)
        self.language_models = LanguageModelsClient(
            auth=auth, hostname=hostname_supplier, config=config
        )
        self.media_sets = MediaSetsClient(auth=auth, hostname=hostname_supplier, config=config)
        self.models = ModelsClient(auth=auth, hostname=hostname_supplier, config=config)
        self.notepad = NotepadClient(auth=auth, hostname=hostname_supplier, config=config)
        self.observability = ObservabilityClient(
            auth=auth, hostname=hostname_supplier, config=config
        )
        self.ontologies = OntologiesClient(auth=auth, hostname=hostname_supplier, config=config)
        self.orchestration = OrchestrationClient(
            auth=auth, hostname=hostname_supplier, config=config
        )
        self.sql_queries = SqlQueriesClient(auth=auth, hostname=hostname_supplier, config=config)
        self.streams = StreamsClient(auth=auth, hostname=hostname_supplier, config=config)
        self.third_party_applications = ThirdPartyApplicationsClient(
            auth=auth, hostname=hostname_supplier, config=config
        )
        self.widgets = WidgetsClient(auth=auth, hostname=hostname_supplier, config=config)


class AsyncFoundryClient:
    """
    The Async Foundry V2 API client.

    :param auth: Required. Your auth configuration.
    :param hostname: Required. Your Foundry hostname (for example, "myfoundry.palantirfoundry.com"). This can also include your API gateway service URI.
    :param config: Optionally specify the configuration for the HTTP session.
    """

    def __init__(
        self,
        auth: typing.Optional[core.Auth] = None,
        hostname: typing.Optional[str] = None,
        config: typing.Optional[core.Config] = None,
        preview: bool = False,
    ):
        if not preview:
            raise ValueError(
                "The AsyncFoundryClient client is in beta. "
                "Please set the preview parameter to True to use it."
            )
        if auth is None:
            auth = get_user_token_auth_from_context_or_environment_vars()

        hostname_supplier = create_hostname_supplier(hostname, config)

        from foundry_sdk.v2.admin._client import AsyncAdminClient
        from foundry_sdk.v2.agents._client import AsyncAgentsClient
        from foundry_sdk.v2.aip_agents._client import AsyncAipAgentsClient
        from foundry_sdk.v2.audit._client import AsyncAuditClient
        from foundry_sdk.v2.checkpoints._client import AsyncCheckpointsClient
        from foundry_sdk.v2.comments._client import AsyncCommentsClient
        from foundry_sdk.v2.connectivity._client import AsyncConnectivityClient
        from foundry_sdk.v2.data_health._client import AsyncDataHealthClient
        from foundry_sdk.v2.datasets._client import AsyncDatasetsClient
        from foundry_sdk.v2.filesystem._client import AsyncFilesystemClient
        from foundry_sdk.v2.functions._client import AsyncFunctionsClient
        from foundry_sdk.v2.language_models._client import AsyncLanguageModelsClient
        from foundry_sdk.v2.media_sets._client import AsyncMediaSetsClient
        from foundry_sdk.v2.models._client import AsyncModelsClient
        from foundry_sdk.v2.notepad._client import AsyncNotepadClient
        from foundry_sdk.v2.observability._client import AsyncObservabilityClient
        from foundry_sdk.v2.ontologies._client import AsyncOntologiesClient
        from foundry_sdk.v2.orchestration._client import AsyncOrchestrationClient
        from foundry_sdk.v2.sql_queries._client import AsyncSqlQueriesClient
        from foundry_sdk.v2.streams._client import AsyncStreamsClient
        from foundry_sdk.v2.third_party_applications._client import (
            AsyncThirdPartyApplicationsClient,
        )  # NOQA
        from foundry_sdk.v2.widgets._client import AsyncWidgetsClient

        self.admin = AsyncAdminClient(auth=auth, hostname=hostname_supplier, config=config)
        self.agents = AsyncAgentsClient(auth=auth, hostname=hostname_supplier, config=config)
        self.aip_agents = AsyncAipAgentsClient(auth=auth, hostname=hostname_supplier, config=config)
        self.audit = AsyncAuditClient(auth=auth, hostname=hostname_supplier, config=config)
        self.checkpoints = AsyncCheckpointsClient(
            auth=auth, hostname=hostname_supplier, config=config
        )
        self.comments = AsyncCommentsClient(auth=auth, hostname=hostname_supplier, config=config)
        self.connectivity = AsyncConnectivityClient(
            auth=auth, hostname=hostname_supplier, config=config
        )
        self.data_health = AsyncDataHealthClient(
            auth=auth, hostname=hostname_supplier, config=config
        )
        self.datasets = AsyncDatasetsClient(auth=auth, hostname=hostname_supplier, config=config)
        self.filesystem = AsyncFilesystemClient(
            auth=auth, hostname=hostname_supplier, config=config
        )
        self.functions = AsyncFunctionsClient(auth=auth, hostname=hostname_supplier, config=config)
        self.language_models = AsyncLanguageModelsClient(
            auth=auth, hostname=hostname_supplier, config=config
        )
        self.media_sets = AsyncMediaSetsClient(auth=auth, hostname=hostname_supplier, config=config)
        self.models = AsyncModelsClient(auth=auth, hostname=hostname_supplier, config=config)
        self.notepad = AsyncNotepadClient(auth=auth, hostname=hostname_supplier, config=config)
        self.observability = AsyncObservabilityClient(
            auth=auth, hostname=hostname_supplier, config=config
        )
        self.ontologies = AsyncOntologiesClient(
            auth=auth, hostname=hostname_supplier, config=config
        )
        self.orchestration = AsyncOrchestrationClient(
            auth=auth, hostname=hostname_supplier, config=config
        )
        self.sql_queries = AsyncSqlQueriesClient(
            auth=auth, hostname=hostname_supplier, config=config
        )
        self.streams = AsyncStreamsClient(auth=auth, hostname=hostname_supplier, config=config)
        self.third_party_applications = AsyncThirdPartyApplicationsClient(
            auth=auth, hostname=hostname_supplier, config=config
        )
        self.widgets = AsyncWidgetsClient(auth=auth, hostname=hostname_supplier, config=config)
