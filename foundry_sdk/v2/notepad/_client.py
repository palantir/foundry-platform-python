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

from foundry_sdk import _core as core


class NotepadClient:
    """
    The API client for the Notepad Namespace.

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

    @cached_property
    def Document(self):
        from foundry_sdk.v2.notepad.document import DocumentClient

        return DocumentClient(
            auth=self._auth,
            hostname=self._hostname_supplier,
            config=self._config,
        )

    @cached_property
    def ExportJob(self):
        from foundry_sdk.v2.notepad.export_job import ExportJobClient

        return ExportJobClient(
            auth=self._auth,
            hostname=self._hostname_supplier,
            config=self._config,
        )

    @cached_property
    def File(self):
        from foundry_sdk.v2.notepad.file import FileClient

        return FileClient(
            auth=self._auth,
            hostname=self._hostname_supplier,
            config=self._config,
        )

    @cached_property
    def Template(self):
        from foundry_sdk.v2.notepad.template import TemplateClient

        return TemplateClient(
            auth=self._auth,
            hostname=self._hostname_supplier,
            config=self._config,
        )


class AsyncNotepadClient:
    """
    The Async API client for the Notepad Namespace.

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
        from foundry_sdk.v2.notepad.document import AsyncDocumentClient
        from foundry_sdk.v2.notepad.export_job import AsyncExportJobClient
        from foundry_sdk.v2.notepad.file import AsyncFileClient
        from foundry_sdk.v2.notepad.template import AsyncTemplateClient

        self.Document = AsyncDocumentClient(auth=auth, hostname=hostname, config=config)

        self.ExportJob = AsyncExportJobClient(auth=auth, hostname=hostname, config=config)

        self.File = AsyncFileClient(auth=auth, hostname=hostname, config=config)

        self.Template = AsyncTemplateClient(auth=auth, hostname=hostname, config=config)
