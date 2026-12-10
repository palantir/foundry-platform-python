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
from foundry_sdk.v2.ontologies import models as ontologies_models


class ActionClient:
    """
    The API client for the Action Resource.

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

        self.with_streaming_response = _ActionClientStreaming(self)
        self.with_raw_response = _ActionClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def apply(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        action: ontologies_models.ActionTypeApiName,
        *,
        parameters: typing.Dict[
            ontologies_models.ParameterId, typing.Optional[ontologies_models.DataValue]
        ],
        attribution: typing.Optional[core_models.Attribution] = None,
        branch: typing.Optional[core_models.FoundryBranch] = None,
        options: typing.Optional[ontologies_models.ApplyActionRequestOptions] = None,
        scenario_rid: typing.Optional[ontologies_models.OntologyScenarioRid] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        trace_parent: typing.Optional[core_models.TraceParent] = None,
        trace_state: typing.Optional[core_models.TraceState] = None,
        transaction_id: typing.Optional[ontologies_models.OntologyTransactionId] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> ontologies_models.SyncApplyActionResponseV2:
        """
        Applies an action using the given parameters.

        Changes to objects or links stored in Object Storage V1 are eventually consistent and may take some time to be visible.
        Edits to objects or links in Object Storage V2 will be visible immediately after the action completes.

        Note that a 200 HTTP status code only indicates that the request was received and processed by the server.
        See the validation result in the response body to determine if the action was applied successfully.

        Omitted parameters use their configured [default values](https://palantir.com/docs/foundry/action-types/parameters-default-value/).
        Without a configured default, omitted scalar parameters resolve to null and list parameters resolve to empty lists.
        Passing null explicitly does not use the parameter's default value. The resolved values must pass action validation.

        For rules-based actions, a property edit configured to use a parameter writes the resolved parameter value.
        Omitting that parameter does not by itself preserve the property's existing value.


        Required scopes: [api:ontologies-read, api:ontologies-write]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param action: The API name of the action to apply. To find the API name for your action, use the **List action types** endpoint or check the **Ontology Manager**.
        :type action: ActionTypeApiName
        :param parameters:
        :type parameters: Dict[ParameterId, Optional[DataValue]]
        :param attribution: The Attribution to be used when executing this request.
        :type attribution: Optional[Attribution]
        :param branch: The Foundry branch to apply the action against. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param options:
        :type options: Optional[ApplyActionRequestOptions]
        :param scenario_rid: The resource identifier of an ontology scenario to apply the action against.
        :type scenario_rid: Optional[OntologyScenarioRid]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param trace_parent: The W3C trace parent header included in the request.
        :type trace_parent: Optional[TraceParent]
        :param trace_state: The W3C trace state header included in the request.
        :type trace_state: Optional[TraceState]
        :param transaction_id: The ID of an Ontology transaction to apply the action against. Transactions are an experimental feature and all workflows may not be supported.
        :type transaction_id: Optional[OntologyTransactionId]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: ontologies_models.SyncApplyActionResponseV2
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/actions/{action}/apply",
                query_params={
                    "branch": branch,
                    "scenarioRid": scenario_rid,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                    "transactionId": transaction_id,
                },
                path_params={
                    "ontology": ontology,
                    "action": action,
                },
                header_params={
                    "attribution": attribution,
                    "traceParent": trace_parent,
                    "traceState": trace_state,
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.ApplyActionRequestV2(
                    options=options,
                    parameters=parameters,
                ),
                response_type=ontologies_models.SyncApplyActionResponseV2,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def apply_batch(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        action: ontologies_models.ActionTypeApiName,
        *,
        requests: typing.List[ontologies_models.BatchApplyActionRequestItem],
        branch: typing.Optional[core_models.FoundryBranch] = None,
        options: typing.Optional[ontologies_models.BatchApplyActionRequestOptions] = None,
        scenario_rid: typing.Optional[ontologies_models.OntologyScenarioRid] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> ontologies_models.BatchApplyActionResponseV2:
        """
        Applies multiple actions (of the same Action Type) using the given parameters.

        Changes to objects or links stored in Object Storage V1 are eventually consistent and may take some time to be visible.
        Edits to objects or links in Object Storage V2 will be visible immediately after the action completes.

        Up to 20 actions may be applied in one call. Actions that only modify objects in Object Storage v2 and do not
        call Functions may receive a higher limit.

        Omitted parameters use their configured [default values](https://palantir.com/docs/foundry/action-types/parameters-default-value/).
        Without a configured default, omitted scalar parameters resolve to null and list parameters resolve to empty lists.
        Passing null explicitly does not use the parameter's default value. The resolved values must pass action validation.

        For rules-based actions, a property edit configured to use a parameter writes the resolved parameter value.
        Omitting that parameter does not by itself preserve the property's existing value.

        Note that [notifications](https://palantir.com/docs/foundry/action-types/notifications/) are not currently supported by this endpoint.


        Required scopes: [api:ontologies-read, api:ontologies-write]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param action: The API name of the action to apply. To find the API name for your action, use the **List action types** endpoint or check the **Ontology Manager**.
        :type action: ActionTypeApiName
        :param requests:
        :type requests: List[BatchApplyActionRequestItem]
        :param branch: The Foundry branch to apply the action against. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param options:
        :type options: Optional[BatchApplyActionRequestOptions]
        :param scenario_rid: The resource identifier of an ontology scenario to apply the actions against.
        :type scenario_rid: Optional[OntologyScenarioRid]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: ontologies_models.BatchApplyActionResponseV2
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/actions/{action}/applyBatch",
                query_params={
                    "branch": branch,
                    "scenarioRid": scenario_rid,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                },
                path_params={
                    "ontology": ontology,
                    "action": action,
                },
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.BatchApplyActionRequestV2(
                    options=options,
                    requests=requests,
                ),
                response_type=ontologies_models.BatchApplyActionResponseV2,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def apply_batch_with_overrides(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        action: ontologies_models.ActionTypeApiName,
        *,
        requests: typing.List[ontologies_models.BatchApplyActionRequestItemWithOverrides],
        branch: typing.Optional[core_models.FoundryBranch] = None,
        options: typing.Optional[ontologies_models.BatchApplyActionRequestOptions] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        scenario_rid: typing.Optional[ontologies_models.OntologyScenarioRid] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> ontologies_models.BatchApplyActionResponseV2:
        """
        Applies multiple actions (of the same Action Type) with per-item overrides
        for UniqueIdentifier and CurrentTime generated action parameters.

        Changes to objects or links stored in Object Storage V1 are eventually consistent and may take some time to be visible.
        Edits to objects or links in Object Storage V2 will be visible immediately after the action completes.

        Up to 20 actions may be applied in one call. Actions that only modify objects in Object Storage v2 and do not
        call Functions may receive a higher limit.

        Note that [notifications](https://palantir.com/docs/foundry/action-types/notifications/) are not currently supported by this endpoint.


        Required scopes: [api:ontologies-read, api:ontologies-write]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param action: The API name of the action to apply. To find the API name for your action, use the **List action types** endpoint or check the **Ontology Manager**.
        :type action: ActionTypeApiName
        :param requests:
        :type requests: List[BatchApplyActionRequestItemWithOverrides]
        :param branch: The Foundry branch to apply the action against. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param options:
        :type options: Optional[BatchApplyActionRequestOptions]
        :param preview: A boolean flag that, when set to true, enables the use of beta features in preview mode.
        :type preview: Optional[PreviewMode]
        :param scenario_rid: The resource identifier of an ontology scenario to apply the actions against.
        :type scenario_rid: Optional[OntologyScenarioRid]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: ontologies_models.BatchApplyActionResponseV2
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/actions/{action}/applyBatchWithOverrides",
                query_params={
                    "branch": branch,
                    "preview": preview,
                    "scenarioRid": scenario_rid,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                },
                path_params={
                    "ontology": ontology,
                    "action": action,
                },
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.BatchApplyActionWithOverridesRequest(
                    options=options,
                    requests=requests,
                ),
                response_type=ontologies_models.BatchApplyActionResponseV2,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def apply_with_overrides(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        action: ontologies_models.ActionTypeApiName,
        *,
        overrides: ontologies_models.ApplyActionOverrides,
        request: ontologies_models.ApplyActionRequestV2,
        branch: typing.Optional[core_models.FoundryBranch] = None,
        idempotency_key: typing.Optional[ontologies_models.IdempotencyKey] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        scenario_rid: typing.Optional[ontologies_models.OntologyScenarioRid] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        transaction_id: typing.Optional[ontologies_models.OntologyTransactionId] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> ontologies_models.SyncApplyActionResponseV2:
        """
        Same as regular apply action operation, but allows specifying overrides for UniqueIdentifier and
        CurrentTime generated action parameters.


        Required scopes: [api:ontologies-read, api:ontologies-write]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param action: The API name of the action to apply. To find the API name for your action, use the **List action types** endpoint or check the **Ontology Manager**.
        :type action: ActionTypeApiName
        :param overrides:
        :type overrides: ApplyActionOverrides
        :param request:
        :type request: ApplyActionRequestV2
        :param branch: The Foundry branch to apply the action against. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param idempotency_key: A client-generated random UUID that lets this request be retried without applying the action's Ontology edits more than once. Generate a new key for each logical request, and reuse it only to retry that request.  While an earlier request with the same key is being processed, retries fail with `ApplyActionAlreadyStarted`. Once it has succeeded, retries fail with `ApplyActionAlreadyCompleted` and the action is not applied again; the original edits and return value are not returned. If it failed, or its validation result was INVALID, retries  also fail, though not necessarily with the same error or response. Use a new key to apply the action again. A  key reused with different parameters or overrides is treated as a retry of the earlier request.  A request that is still processing after 10 minutes no longer blocks retries, which may then apply the action again. Keys are retained for one week. The key is ignored when `request.options.mode` is `VALIDATE_ONLY`.  Only Ontology edits are deduplicated. Side effects configured on the action type, such as notifications and webhooks, and the effects of functions called by the action are not guaranteed to happen only once.
        :type idempotency_key: Optional[IdempotencyKey]
        :param preview: A boolean flag that, when set to true, enables the use of beta features in preview mode.
        :type preview: Optional[PreviewMode]
        :param scenario_rid: The resource identifier of an ontology scenario to apply the action against.
        :type scenario_rid: Optional[OntologyScenarioRid]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param transaction_id: The ID of an Ontology transaction to apply the action against. Transactions are an experimental feature and all workflows may not be supported.
        :type transaction_id: Optional[OntologyTransactionId]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: ontologies_models.SyncApplyActionResponseV2
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/actions/{action}/applyWithOverrides",
                query_params={
                    "branch": branch,
                    "idempotencyKey": idempotency_key,
                    "preview": preview,
                    "scenarioRid": scenario_rid,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                    "transactionId": transaction_id,
                },
                path_params={
                    "ontology": ontology,
                    "action": action,
                },
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.ApplyActionWithOverridesRequest(
                    request=request,
                    overrides=overrides,
                ),
                response_type=ontologies_models.SyncApplyActionResponseV2,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _ActionClientRaw:
    def __init__(self, client: ActionClient) -> None:
        def apply(_: ontologies_models.SyncApplyActionResponseV2): ...
        def apply_batch(_: ontologies_models.BatchApplyActionResponseV2): ...
        def apply_batch_with_overrides(_: ontologies_models.BatchApplyActionResponseV2): ...
        def apply_with_overrides(_: ontologies_models.SyncApplyActionResponseV2): ...

        self.apply = core.with_raw_response(apply, client.apply)
        self.apply_batch = core.with_raw_response(apply_batch, client.apply_batch)
        self.apply_batch_with_overrides = core.with_raw_response(
            apply_batch_with_overrides, client.apply_batch_with_overrides
        )
        self.apply_with_overrides = core.with_raw_response(
            apply_with_overrides, client.apply_with_overrides
        )


class _ActionClientStreaming:
    def __init__(self, client: ActionClient) -> None:
        def apply(_: ontologies_models.SyncApplyActionResponseV2): ...
        def apply_batch(_: ontologies_models.BatchApplyActionResponseV2): ...
        def apply_batch_with_overrides(_: ontologies_models.BatchApplyActionResponseV2): ...
        def apply_with_overrides(_: ontologies_models.SyncApplyActionResponseV2): ...

        self.apply = core.with_streaming_response(apply, client.apply)
        self.apply_batch = core.with_streaming_response(apply_batch, client.apply_batch)
        self.apply_batch_with_overrides = core.with_streaming_response(
            apply_batch_with_overrides, client.apply_batch_with_overrides
        )
        self.apply_with_overrides = core.with_streaming_response(
            apply_with_overrides, client.apply_with_overrides
        )


class AsyncActionClient:
    """
    The API client for the Action Resource.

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

        self.with_streaming_response = _AsyncActionClientStreaming(self)
        self.with_raw_response = _AsyncActionClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def apply(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        action: ontologies_models.ActionTypeApiName,
        *,
        parameters: typing.Dict[
            ontologies_models.ParameterId, typing.Optional[ontologies_models.DataValue]
        ],
        attribution: typing.Optional[core_models.Attribution] = None,
        branch: typing.Optional[core_models.FoundryBranch] = None,
        options: typing.Optional[ontologies_models.ApplyActionRequestOptions] = None,
        scenario_rid: typing.Optional[ontologies_models.OntologyScenarioRid] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        trace_parent: typing.Optional[core_models.TraceParent] = None,
        trace_state: typing.Optional[core_models.TraceState] = None,
        transaction_id: typing.Optional[ontologies_models.OntologyTransactionId] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[ontologies_models.SyncApplyActionResponseV2]:
        """
        Applies an action using the given parameters.

        Changes to objects or links stored in Object Storage V1 are eventually consistent and may take some time to be visible.
        Edits to objects or links in Object Storage V2 will be visible immediately after the action completes.

        Note that a 200 HTTP status code only indicates that the request was received and processed by the server.
        See the validation result in the response body to determine if the action was applied successfully.

        Omitted parameters use their configured [default values](https://palantir.com/docs/foundry/action-types/parameters-default-value/).
        Without a configured default, omitted scalar parameters resolve to null and list parameters resolve to empty lists.
        Passing null explicitly does not use the parameter's default value. The resolved values must pass action validation.

        For rules-based actions, a property edit configured to use a parameter writes the resolved parameter value.
        Omitting that parameter does not by itself preserve the property's existing value.


        Required scopes: [api:ontologies-read, api:ontologies-write]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param action: The API name of the action to apply. To find the API name for your action, use the **List action types** endpoint or check the **Ontology Manager**.
        :type action: ActionTypeApiName
        :param parameters:
        :type parameters: Dict[ParameterId, Optional[DataValue]]
        :param attribution: The Attribution to be used when executing this request.
        :type attribution: Optional[Attribution]
        :param branch: The Foundry branch to apply the action against. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param options:
        :type options: Optional[ApplyActionRequestOptions]
        :param scenario_rid: The resource identifier of an ontology scenario to apply the action against.
        :type scenario_rid: Optional[OntologyScenarioRid]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param trace_parent: The W3C trace parent header included in the request.
        :type trace_parent: Optional[TraceParent]
        :param trace_state: The W3C trace state header included in the request.
        :type trace_state: Optional[TraceState]
        :param transaction_id: The ID of an Ontology transaction to apply the action against. Transactions are an experimental feature and all workflows may not be supported.
        :type transaction_id: Optional[OntologyTransactionId]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[ontologies_models.SyncApplyActionResponseV2]
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/actions/{action}/apply",
                query_params={
                    "branch": branch,
                    "scenarioRid": scenario_rid,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                    "transactionId": transaction_id,
                },
                path_params={
                    "ontology": ontology,
                    "action": action,
                },
                header_params={
                    "attribution": attribution,
                    "traceParent": trace_parent,
                    "traceState": trace_state,
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.ApplyActionRequestV2(
                    options=options,
                    parameters=parameters,
                ),
                response_type=ontologies_models.SyncApplyActionResponseV2,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def apply_batch(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        action: ontologies_models.ActionTypeApiName,
        *,
        requests: typing.List[ontologies_models.BatchApplyActionRequestItem],
        branch: typing.Optional[core_models.FoundryBranch] = None,
        options: typing.Optional[ontologies_models.BatchApplyActionRequestOptions] = None,
        scenario_rid: typing.Optional[ontologies_models.OntologyScenarioRid] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[ontologies_models.BatchApplyActionResponseV2]:
        """
        Applies multiple actions (of the same Action Type) using the given parameters.

        Changes to objects or links stored in Object Storage V1 are eventually consistent and may take some time to be visible.
        Edits to objects or links in Object Storage V2 will be visible immediately after the action completes.

        Up to 20 actions may be applied in one call. Actions that only modify objects in Object Storage v2 and do not
        call Functions may receive a higher limit.

        Omitted parameters use their configured [default values](https://palantir.com/docs/foundry/action-types/parameters-default-value/).
        Without a configured default, omitted scalar parameters resolve to null and list parameters resolve to empty lists.
        Passing null explicitly does not use the parameter's default value. The resolved values must pass action validation.

        For rules-based actions, a property edit configured to use a parameter writes the resolved parameter value.
        Omitting that parameter does not by itself preserve the property's existing value.

        Note that [notifications](https://palantir.com/docs/foundry/action-types/notifications/) are not currently supported by this endpoint.


        Required scopes: [api:ontologies-read, api:ontologies-write]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param action: The API name of the action to apply. To find the API name for your action, use the **List action types** endpoint or check the **Ontology Manager**.
        :type action: ActionTypeApiName
        :param requests:
        :type requests: List[BatchApplyActionRequestItem]
        :param branch: The Foundry branch to apply the action against. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param options:
        :type options: Optional[BatchApplyActionRequestOptions]
        :param scenario_rid: The resource identifier of an ontology scenario to apply the actions against.
        :type scenario_rid: Optional[OntologyScenarioRid]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[ontologies_models.BatchApplyActionResponseV2]
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/actions/{action}/applyBatch",
                query_params={
                    "branch": branch,
                    "scenarioRid": scenario_rid,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                },
                path_params={
                    "ontology": ontology,
                    "action": action,
                },
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.BatchApplyActionRequestV2(
                    options=options,
                    requests=requests,
                ),
                response_type=ontologies_models.BatchApplyActionResponseV2,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def apply_batch_with_overrides(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        action: ontologies_models.ActionTypeApiName,
        *,
        requests: typing.List[ontologies_models.BatchApplyActionRequestItemWithOverrides],
        branch: typing.Optional[core_models.FoundryBranch] = None,
        options: typing.Optional[ontologies_models.BatchApplyActionRequestOptions] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        scenario_rid: typing.Optional[ontologies_models.OntologyScenarioRid] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[ontologies_models.BatchApplyActionResponseV2]:
        """
        Applies multiple actions (of the same Action Type) with per-item overrides
        for UniqueIdentifier and CurrentTime generated action parameters.

        Changes to objects or links stored in Object Storage V1 are eventually consistent and may take some time to be visible.
        Edits to objects or links in Object Storage V2 will be visible immediately after the action completes.

        Up to 20 actions may be applied in one call. Actions that only modify objects in Object Storage v2 and do not
        call Functions may receive a higher limit.

        Note that [notifications](https://palantir.com/docs/foundry/action-types/notifications/) are not currently supported by this endpoint.


        Required scopes: [api:ontologies-read, api:ontologies-write]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param action: The API name of the action to apply. To find the API name for your action, use the **List action types** endpoint or check the **Ontology Manager**.
        :type action: ActionTypeApiName
        :param requests:
        :type requests: List[BatchApplyActionRequestItemWithOverrides]
        :param branch: The Foundry branch to apply the action against. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param options:
        :type options: Optional[BatchApplyActionRequestOptions]
        :param preview: A boolean flag that, when set to true, enables the use of beta features in preview mode.
        :type preview: Optional[PreviewMode]
        :param scenario_rid: The resource identifier of an ontology scenario to apply the actions against.
        :type scenario_rid: Optional[OntologyScenarioRid]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[ontologies_models.BatchApplyActionResponseV2]
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/actions/{action}/applyBatchWithOverrides",
                query_params={
                    "branch": branch,
                    "preview": preview,
                    "scenarioRid": scenario_rid,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                },
                path_params={
                    "ontology": ontology,
                    "action": action,
                },
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.BatchApplyActionWithOverridesRequest(
                    options=options,
                    requests=requests,
                ),
                response_type=ontologies_models.BatchApplyActionResponseV2,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def apply_with_overrides(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        action: ontologies_models.ActionTypeApiName,
        *,
        overrides: ontologies_models.ApplyActionOverrides,
        request: ontologies_models.ApplyActionRequestV2,
        branch: typing.Optional[core_models.FoundryBranch] = None,
        idempotency_key: typing.Optional[ontologies_models.IdempotencyKey] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        scenario_rid: typing.Optional[ontologies_models.OntologyScenarioRid] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        transaction_id: typing.Optional[ontologies_models.OntologyTransactionId] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[ontologies_models.SyncApplyActionResponseV2]:
        """
        Same as regular apply action operation, but allows specifying overrides for UniqueIdentifier and
        CurrentTime generated action parameters.


        Required scopes: [api:ontologies-read, api:ontologies-write]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param action: The API name of the action to apply. To find the API name for your action, use the **List action types** endpoint or check the **Ontology Manager**.
        :type action: ActionTypeApiName
        :param overrides:
        :type overrides: ApplyActionOverrides
        :param request:
        :type request: ApplyActionRequestV2
        :param branch: The Foundry branch to apply the action against. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param idempotency_key: A client-generated random UUID that lets this request be retried without applying the action's Ontology edits more than once. Generate a new key for each logical request, and reuse it only to retry that request.  While an earlier request with the same key is being processed, retries fail with `ApplyActionAlreadyStarted`. Once it has succeeded, retries fail with `ApplyActionAlreadyCompleted` and the action is not applied again; the original edits and return value are not returned. If it failed, or its validation result was INVALID, retries  also fail, though not necessarily with the same error or response. Use a new key to apply the action again. A  key reused with different parameters or overrides is treated as a retry of the earlier request.  A request that is still processing after 10 minutes no longer blocks retries, which may then apply the action again. Keys are retained for one week. The key is ignored when `request.options.mode` is `VALIDATE_ONLY`.  Only Ontology edits are deduplicated. Side effects configured on the action type, such as notifications and webhooks, and the effects of functions called by the action are not guaranteed to happen only once.
        :type idempotency_key: Optional[IdempotencyKey]
        :param preview: A boolean flag that, when set to true, enables the use of beta features in preview mode.
        :type preview: Optional[PreviewMode]
        :param scenario_rid: The resource identifier of an ontology scenario to apply the action against.
        :type scenario_rid: Optional[OntologyScenarioRid]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param transaction_id: The ID of an Ontology transaction to apply the action against. Transactions are an experimental feature and all workflows may not be supported.
        :type transaction_id: Optional[OntologyTransactionId]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[ontologies_models.SyncApplyActionResponseV2]
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/actions/{action}/applyWithOverrides",
                query_params={
                    "branch": branch,
                    "idempotencyKey": idempotency_key,
                    "preview": preview,
                    "scenarioRid": scenario_rid,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                    "transactionId": transaction_id,
                },
                path_params={
                    "ontology": ontology,
                    "action": action,
                },
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.ApplyActionWithOverridesRequest(
                    request=request,
                    overrides=overrides,
                ),
                response_type=ontologies_models.SyncApplyActionResponseV2,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _AsyncActionClientRaw:
    def __init__(self, client: AsyncActionClient) -> None:
        def apply(_: ontologies_models.SyncApplyActionResponseV2): ...
        def apply_batch(_: ontologies_models.BatchApplyActionResponseV2): ...
        def apply_batch_with_overrides(_: ontologies_models.BatchApplyActionResponseV2): ...
        def apply_with_overrides(_: ontologies_models.SyncApplyActionResponseV2): ...

        self.apply = core.async_with_raw_response(apply, client.apply)
        self.apply_batch = core.async_with_raw_response(apply_batch, client.apply_batch)
        self.apply_batch_with_overrides = core.async_with_raw_response(
            apply_batch_with_overrides, client.apply_batch_with_overrides
        )
        self.apply_with_overrides = core.async_with_raw_response(
            apply_with_overrides, client.apply_with_overrides
        )


class _AsyncActionClientStreaming:
    def __init__(self, client: AsyncActionClient) -> None:
        def apply(_: ontologies_models.SyncApplyActionResponseV2): ...
        def apply_batch(_: ontologies_models.BatchApplyActionResponseV2): ...
        def apply_batch_with_overrides(_: ontologies_models.BatchApplyActionResponseV2): ...
        def apply_with_overrides(_: ontologies_models.SyncApplyActionResponseV2): ...

        self.apply = core.async_with_streaming_response(apply, client.apply)
        self.apply_batch = core.async_with_streaming_response(apply_batch, client.apply_batch)
        self.apply_batch_with_overrides = core.async_with_streaming_response(
            apply_batch_with_overrides, client.apply_batch_with_overrides
        )
        self.apply_with_overrides = core.async_with_streaming_response(
            apply_with_overrides, client.apply_with_overrides
        )
