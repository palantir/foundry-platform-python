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
from foundry_sdk.v2.models import errors as models_errors
from foundry_sdk.v2.models import models as models_models


class LiveDeploymentClient:
    """
    The API client for the LiveDeployment Resource.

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

        self.with_streaming_response = _LiveDeploymentClientStreaming(self)
        self.with_raw_response = _LiveDeploymentClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def create(
        self,
        *,
        deployment_type: models_models.CreateLiveDeploymentTarget,
        runtime_configuration: models_models.LiveDeploymentRuntimeConfiguration,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> models_models.LiveDeployment:
        """
        Creates a new live deployment for a model version with the specified runtime configuration. The deployment will begin provisioning compute resources and deploying the target model version.


        Required scopes: [api:models-write]

        :param deployment_type: The target model source for the live deployment. Determines which model and version selection strategy to use when creating the deployment.
        :type deployment_type: CreateLiveDeploymentTarget
        :param runtime_configuration: The compute resource configuration for the deployment.
        :type runtime_configuration: LiveDeploymentRuntimeConfiguration
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: models_models.LiveDeployment

        :raises CreateLiveDeploymentPermissionDenied: Could not create the LiveDeployment.
        :raises DeploymentSourceCannotExportResourceMarkings: The source does not have exports enabled for all effective markings on the deployed resource.
        :raises DeploymentSourceNotEnabledForComputeModules: The source is not enabled for use by Compute Modules.
        :raises DeploymentSourceNotImportedIntoProject: The source must be in, or imported into, the live deployment's project.
        :raises GpuTypeNotAvailable: The requested GPU type is not available. Use a GPU type that is available in the deployment's resource queue.
        :raises InvalidAdapterRuntimeConfiguration: The adapter runtime configuration overrides are invalid. See the reason for details.
        :raises InvalidGpuCount: The GPU count is invalid. The GPU count must be between 1 and the maximum allowed for the requested GPU type.
        :raises ModelNotFound: The given Model could not be found.
        :raises ReservedEnvironmentVariable: The provided environment variable name is reserved for use by the deployment runtime.
        :raises ThreadCountTooHigh: The specified thread count exceeds the maximum allowed value.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/models/liveDeployments",
                query_params={
                    "preview": preview,
                },
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=models_models.CreateLiveDeploymentRequest(
                    deployment_type=deployment_type,
                    runtime_configuration=runtime_configuration,
                ),
                response_type=models_models.LiveDeployment,
                request_timeout=request_timeout,
                throwable_errors={
                    "CreateLiveDeploymentPermissionDenied": models_errors.CreateLiveDeploymentPermissionDenied,
                    "DeploymentSourceCannotExportResourceMarkings": models_errors.DeploymentSourceCannotExportResourceMarkings,
                    "DeploymentSourceNotEnabledForComputeModules": models_errors.DeploymentSourceNotEnabledForComputeModules,
                    "DeploymentSourceNotImportedIntoProject": models_errors.DeploymentSourceNotImportedIntoProject,
                    "GpuTypeNotAvailable": models_errors.GpuTypeNotAvailable,
                    "InvalidAdapterRuntimeConfiguration": models_errors.InvalidAdapterRuntimeConfiguration,
                    "InvalidGpuCount": models_errors.InvalidGpuCount,
                    "ModelNotFound": models_errors.ModelNotFound,
                    "ReservedEnvironmentVariable": models_errors.ReservedEnvironmentVariable,
                    "ThreadCountTooHigh": models_errors.ThreadCountTooHigh,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def disable(
        self,
        live_deployment_rid: models_models.LiveDeploymentRid,
        *,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> None:
        """
        Disables the live deployment and removes its running replicas while retaining its model and runtime configuration.


        Required scopes: [api:models-write]

        :param live_deployment_rid:
        :type live_deployment_rid: LiveDeploymentRid
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: None

        :raises DisableLiveDeploymentPermissionDenied: Could not disable the LiveDeployment.
        :raises LiveDeploymentNotFound: The specified live deployment was not found.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/models/liveDeployments/{liveDeploymentRid}/disable",
                query_params={
                    "preview": preview,
                },
                path_params={
                    "liveDeploymentRid": live_deployment_rid,
                },
                header_params={},
                body=None,
                response_type=None,
                request_timeout=request_timeout,
                throwable_errors={
                    "DisableLiveDeploymentPermissionDenied": models_errors.DisableLiveDeploymentPermissionDenied,
                    "LiveDeploymentNotFound": models_errors.LiveDeploymentNotFound,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def get(
        self,
        live_deployment_rid: models_models.LiveDeploymentRid,
        *,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> models_models.LiveDeployment:
        """
        Retrieves a live deployment by its Resource Identifier (RID), including its deployed model version and runtime configuration.


        Required scopes: [api:models-read]

        :param live_deployment_rid:
        :type live_deployment_rid: LiveDeploymentRid
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: models_models.LiveDeployment

        :raises LiveDeploymentNotFound: The specified live deployment was not found.
        :raises UnsupportedLiveDeployment: The Live Deployment type is not supported by the API.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/models/liveDeployments/{liveDeploymentRid}",
                query_params={
                    "preview": preview,
                },
                path_params={
                    "liveDeploymentRid": live_deployment_rid,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=models_models.LiveDeployment,
                request_timeout=request_timeout,
                throwable_errors={
                    "LiveDeploymentNotFound": models_errors.LiveDeploymentNotFound,
                    "UnsupportedLiveDeployment": models_errors.UnsupportedLiveDeployment,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def list(
        self,
        *,
        model_rid: models_models.ModelRid,
        branch: typing.Optional[core_models.BranchName] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> models_models.ListLiveDeploymentsResponse:
        """
        Lists direct live deployments for the specified Model, optionally filtered by branch. Only direct deployments (those tracking the latest model version on a branch) are returned.


        Required scopes: [api:models-read]

        :param model_rid: The Resource Identifier (RID) of the Model to list live deployments for.
        :type model_rid: ModelRid
        :param branch: If provided, only return the live deployment associated with this branch.
        :type branch: Optional[BranchName]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: models_models.ListLiveDeploymentsResponse

        :raises ModelNotFound: The given Model could not be found.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/models/liveDeployments",
                query_params={
                    "modelRid": model_rid,
                    "branch": branch,
                    "preview": preview,
                },
                path_params={},
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=models_models.ListLiveDeploymentsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "ModelNotFound": models_errors.ModelNotFound,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def replace(
        self,
        live_deployment_rid: models_models.LiveDeploymentRid,
        *,
        runtime_configuration: models_models.LiveDeploymentRuntimeConfiguration,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> models_models.LiveDeployment:
        """
        Updates the runtime configuration of the live deployment. The deployment will apply the new configuration to the running replicas.


        Required scopes: [api:models-write]

        :param live_deployment_rid:
        :type live_deployment_rid: LiveDeploymentRid
        :param runtime_configuration: The compute resource configuration for the deployment.
        :type runtime_configuration: LiveDeploymentRuntimeConfiguration
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: models_models.LiveDeployment

        :raises DeploymentSourceCannotExportResourceMarkings: The source does not have exports enabled for all effective markings on the deployed resource.
        :raises DeploymentSourceNotEnabledForComputeModules: The source is not enabled for use by Compute Modules.
        :raises DeploymentSourceNotImportedIntoProject: The source must be in, or imported into, the live deployment's project.
        :raises GpuTypeNotAvailable: The requested GPU type is not available. Use a GPU type that is available in the deployment's resource queue.
        :raises InvalidAdapterRuntimeConfiguration: The adapter runtime configuration overrides are invalid. See the reason for details.
        :raises InvalidGpuCount: The GPU count is invalid. The GPU count must be between 1 and the maximum allowed for the requested GPU type.
        :raises LiveDeploymentNotFound: The specified live deployment was not found.
        :raises LiveDeploymentSourcesCannotBeUpdatedWhileRunning: Sources can only be updated when the live deployment is disabled.
        :raises ReplaceLiveDeploymentPermissionDenied: Could not replace the LiveDeployment.
        :raises ReservedEnvironmentVariable: The provided environment variable name is reserved for use by the deployment runtime.
        :raises ThreadCountTooHigh: The specified thread count exceeds the maximum allowed value.
        :raises UnsupportedLiveDeployment: The Live Deployment type is not supported by the API.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="PUT",
                resource_path="/v2/models/liveDeployments/{liveDeploymentRid}",
                query_params={
                    "preview": preview,
                },
                path_params={
                    "liveDeploymentRid": live_deployment_rid,
                },
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=models_models.ReplaceLiveDeploymentRequest(
                    runtime_configuration=runtime_configuration,
                ),
                response_type=models_models.LiveDeployment,
                request_timeout=request_timeout,
                throwable_errors={
                    "DeploymentSourceCannotExportResourceMarkings": models_errors.DeploymentSourceCannotExportResourceMarkings,
                    "DeploymentSourceNotEnabledForComputeModules": models_errors.DeploymentSourceNotEnabledForComputeModules,
                    "DeploymentSourceNotImportedIntoProject": models_errors.DeploymentSourceNotImportedIntoProject,
                    "GpuTypeNotAvailable": models_errors.GpuTypeNotAvailable,
                    "InvalidAdapterRuntimeConfiguration": models_errors.InvalidAdapterRuntimeConfiguration,
                    "InvalidGpuCount": models_errors.InvalidGpuCount,
                    "LiveDeploymentNotFound": models_errors.LiveDeploymentNotFound,
                    "LiveDeploymentSourcesCannotBeUpdatedWhileRunning": models_errors.LiveDeploymentSourcesCannotBeUpdatedWhileRunning,
                    "ReplaceLiveDeploymentPermissionDenied": models_errors.ReplaceLiveDeploymentPermissionDenied,
                    "ReservedEnvironmentVariable": models_errors.ReservedEnvironmentVariable,
                    "ThreadCountTooHigh": models_errors.ThreadCountTooHigh,
                    "UnsupportedLiveDeployment": models_errors.UnsupportedLiveDeployment,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def start(
        self,
        live_deployment_rid: models_models.LiveDeploymentRid,
        *,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> None:
        """
        Starts the live deployment. If the deployment is already starting or running, this operation has no effect.


        Required scopes: [api:models-write]

        :param live_deployment_rid:
        :type live_deployment_rid: LiveDeploymentRid
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: None

        :raises LiveDeploymentNotFound: The specified live deployment was not found.
        :raises StartLiveDeploymentPermissionDenied: Could not start the LiveDeployment.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/models/liveDeployments/{liveDeploymentRid}/start",
                query_params={
                    "preview": preview,
                },
                path_params={
                    "liveDeploymentRid": live_deployment_rid,
                },
                header_params={},
                body=None,
                response_type=None,
                request_timeout=request_timeout,
                throwable_errors={
                    "LiveDeploymentNotFound": models_errors.LiveDeploymentNotFound,
                    "StartLiveDeploymentPermissionDenied": models_errors.StartLiveDeploymentPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def transform_json(
        self,
        live_deployment_rid: models_models.LiveDeploymentRid,
        *,
        input: typing.Dict[str, typing.Any],
        attribution: typing.Optional[core_models.Attribution] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        trace_parent: typing.Optional[core_models.TraceParent] = None,
        trace_state: typing.Optional[core_models.TraceState] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> models_models.TransformLiveDeploymentResponse:
        """
        Performs inference on the live deployment.


        Required scopes: [api:models-execute]

        :param live_deployment_rid:
        :type live_deployment_rid: LiveDeploymentRid
        :param input: The input data for the model inference. The structure should match the model's transform API specification, where each key is an input name and the value is the corresponding input data.
        :type input: Dict[str, Any]
        :param attribution:
        :type attribution: Optional[Attribution]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param trace_parent:
        :type trace_parent: Optional[TraceParent]
        :param trace_state:
        :type trace_state: Optional[TraceState]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: models_models.TransformLiveDeploymentResponse

        :raises InferenceFailure: The inference request failed due to a model execution error or unexpected internal issue. This typically indicates a problem with the model itself rather than the input data.
        :raises InferenceInvalidInput: The inference request contains invalid input data that does not match the model's API specification. Check the error type for specific validation failure details.
        :raises InferenceTimeout: The live deployment took longer than 5 minutes to respond to the inference request. This typically indicates the model execution is taking too long or the deployment is under heavy load.
        :raises LiveDeploymentNotFound: The specified live deployment was not found.
        :raises TransformJsonLiveDeploymentPermissionDenied: Could not transformJson the LiveDeployment.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/models/liveDeployments/{liveDeploymentRid}/transformJson",
                query_params={
                    "preview": preview,
                },
                path_params={
                    "liveDeploymentRid": live_deployment_rid,
                },
                header_params={
                    "attribution": attribution,
                    "traceParent": trace_parent,
                    "traceState": trace_state,
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=models_models.TransformJsonLiveDeploymentRequest(
                    input=input,
                ),
                response_type=models_models.TransformLiveDeploymentResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "InferenceFailure": models_errors.InferenceFailure,
                    "InferenceInvalidInput": models_errors.InferenceInvalidInput,
                    "InferenceTimeout": models_errors.InferenceTimeout,
                    "LiveDeploymentNotFound": models_errors.LiveDeploymentNotFound,
                    "TransformJsonLiveDeploymentPermissionDenied": models_errors.TransformJsonLiveDeploymentPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _LiveDeploymentClientRaw:
    def __init__(self, client: LiveDeploymentClient) -> None:
        def create(_: models_models.LiveDeployment): ...
        def disable(_: None): ...
        def get(_: models_models.LiveDeployment): ...
        def list(_: models_models.ListLiveDeploymentsResponse): ...
        def replace(_: models_models.LiveDeployment): ...
        def start(_: None): ...
        def transform_json(_: models_models.TransformLiveDeploymentResponse): ...

        self.create = core.with_raw_response(create, client.create)
        self.disable = core.with_raw_response(disable, client.disable)
        self.get = core.with_raw_response(get, client.get)
        self.list = core.with_raw_response(list, client.list)
        self.replace = core.with_raw_response(replace, client.replace)
        self.start = core.with_raw_response(start, client.start)
        self.transform_json = core.with_raw_response(transform_json, client.transform_json)


class _LiveDeploymentClientStreaming:
    def __init__(self, client: LiveDeploymentClient) -> None:
        def create(_: models_models.LiveDeployment): ...
        def get(_: models_models.LiveDeployment): ...
        def list(_: models_models.ListLiveDeploymentsResponse): ...
        def replace(_: models_models.LiveDeployment): ...
        def transform_json(_: models_models.TransformLiveDeploymentResponse): ...

        self.create = core.with_streaming_response(create, client.create)
        self.get = core.with_streaming_response(get, client.get)
        self.list = core.with_streaming_response(list, client.list)
        self.replace = core.with_streaming_response(replace, client.replace)
        self.transform_json = core.with_streaming_response(transform_json, client.transform_json)


class AsyncLiveDeploymentClient:
    """
    The API client for the LiveDeployment Resource.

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

        self.with_streaming_response = _AsyncLiveDeploymentClientStreaming(self)
        self.with_raw_response = _AsyncLiveDeploymentClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def create(
        self,
        *,
        deployment_type: models_models.CreateLiveDeploymentTarget,
        runtime_configuration: models_models.LiveDeploymentRuntimeConfiguration,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[models_models.LiveDeployment]:
        """
        Creates a new live deployment for a model version with the specified runtime configuration. The deployment will begin provisioning compute resources and deploying the target model version.


        Required scopes: [api:models-write]

        :param deployment_type: The target model source for the live deployment. Determines which model and version selection strategy to use when creating the deployment.
        :type deployment_type: CreateLiveDeploymentTarget
        :param runtime_configuration: The compute resource configuration for the deployment.
        :type runtime_configuration: LiveDeploymentRuntimeConfiguration
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[models_models.LiveDeployment]

        :raises CreateLiveDeploymentPermissionDenied: Could not create the LiveDeployment.
        :raises DeploymentSourceCannotExportResourceMarkings: The source does not have exports enabled for all effective markings on the deployed resource.
        :raises DeploymentSourceNotEnabledForComputeModules: The source is not enabled for use by Compute Modules.
        :raises DeploymentSourceNotImportedIntoProject: The source must be in, or imported into, the live deployment's project.
        :raises GpuTypeNotAvailable: The requested GPU type is not available. Use a GPU type that is available in the deployment's resource queue.
        :raises InvalidAdapterRuntimeConfiguration: The adapter runtime configuration overrides are invalid. See the reason for details.
        :raises InvalidGpuCount: The GPU count is invalid. The GPU count must be between 1 and the maximum allowed for the requested GPU type.
        :raises ModelNotFound: The given Model could not be found.
        :raises ReservedEnvironmentVariable: The provided environment variable name is reserved for use by the deployment runtime.
        :raises ThreadCountTooHigh: The specified thread count exceeds the maximum allowed value.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/models/liveDeployments",
                query_params={
                    "preview": preview,
                },
                path_params={},
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=models_models.CreateLiveDeploymentRequest(
                    deployment_type=deployment_type,
                    runtime_configuration=runtime_configuration,
                ),
                response_type=models_models.LiveDeployment,
                request_timeout=request_timeout,
                throwable_errors={
                    "CreateLiveDeploymentPermissionDenied": models_errors.CreateLiveDeploymentPermissionDenied,
                    "DeploymentSourceCannotExportResourceMarkings": models_errors.DeploymentSourceCannotExportResourceMarkings,
                    "DeploymentSourceNotEnabledForComputeModules": models_errors.DeploymentSourceNotEnabledForComputeModules,
                    "DeploymentSourceNotImportedIntoProject": models_errors.DeploymentSourceNotImportedIntoProject,
                    "GpuTypeNotAvailable": models_errors.GpuTypeNotAvailable,
                    "InvalidAdapterRuntimeConfiguration": models_errors.InvalidAdapterRuntimeConfiguration,
                    "InvalidGpuCount": models_errors.InvalidGpuCount,
                    "ModelNotFound": models_errors.ModelNotFound,
                    "ReservedEnvironmentVariable": models_errors.ReservedEnvironmentVariable,
                    "ThreadCountTooHigh": models_errors.ThreadCountTooHigh,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def disable(
        self,
        live_deployment_rid: models_models.LiveDeploymentRid,
        *,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[None]:
        """
        Disables the live deployment and removes its running replicas while retaining its model and runtime configuration.


        Required scopes: [api:models-write]

        :param live_deployment_rid:
        :type live_deployment_rid: LiveDeploymentRid
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[None]

        :raises DisableLiveDeploymentPermissionDenied: Could not disable the LiveDeployment.
        :raises LiveDeploymentNotFound: The specified live deployment was not found.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/models/liveDeployments/{liveDeploymentRid}/disable",
                query_params={
                    "preview": preview,
                },
                path_params={
                    "liveDeploymentRid": live_deployment_rid,
                },
                header_params={},
                body=None,
                response_type=None,
                request_timeout=request_timeout,
                throwable_errors={
                    "DisableLiveDeploymentPermissionDenied": models_errors.DisableLiveDeploymentPermissionDenied,
                    "LiveDeploymentNotFound": models_errors.LiveDeploymentNotFound,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def get(
        self,
        live_deployment_rid: models_models.LiveDeploymentRid,
        *,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[models_models.LiveDeployment]:
        """
        Retrieves a live deployment by its Resource Identifier (RID), including its deployed model version and runtime configuration.


        Required scopes: [api:models-read]

        :param live_deployment_rid:
        :type live_deployment_rid: LiveDeploymentRid
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[models_models.LiveDeployment]

        :raises LiveDeploymentNotFound: The specified live deployment was not found.
        :raises UnsupportedLiveDeployment: The Live Deployment type is not supported by the API.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/models/liveDeployments/{liveDeploymentRid}",
                query_params={
                    "preview": preview,
                },
                path_params={
                    "liveDeploymentRid": live_deployment_rid,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=models_models.LiveDeployment,
                request_timeout=request_timeout,
                throwable_errors={
                    "LiveDeploymentNotFound": models_errors.LiveDeploymentNotFound,
                    "UnsupportedLiveDeployment": models_errors.UnsupportedLiveDeployment,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def list(
        self,
        *,
        model_rid: models_models.ModelRid,
        branch: typing.Optional[core_models.BranchName] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[models_models.ListLiveDeploymentsResponse]:
        """
        Lists direct live deployments for the specified Model, optionally filtered by branch. Only direct deployments (those tracking the latest model version on a branch) are returned.


        Required scopes: [api:models-read]

        :param model_rid: The Resource Identifier (RID) of the Model to list live deployments for.
        :type model_rid: ModelRid
        :param branch: If provided, only return the live deployment associated with this branch.
        :type branch: Optional[BranchName]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[models_models.ListLiveDeploymentsResponse]

        :raises ModelNotFound: The given Model could not be found.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/models/liveDeployments",
                query_params={
                    "modelRid": model_rid,
                    "branch": branch,
                    "preview": preview,
                },
                path_params={},
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=models_models.ListLiveDeploymentsResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "ModelNotFound": models_errors.ModelNotFound,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def replace(
        self,
        live_deployment_rid: models_models.LiveDeploymentRid,
        *,
        runtime_configuration: models_models.LiveDeploymentRuntimeConfiguration,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[models_models.LiveDeployment]:
        """
        Updates the runtime configuration of the live deployment. The deployment will apply the new configuration to the running replicas.


        Required scopes: [api:models-write]

        :param live_deployment_rid:
        :type live_deployment_rid: LiveDeploymentRid
        :param runtime_configuration: The compute resource configuration for the deployment.
        :type runtime_configuration: LiveDeploymentRuntimeConfiguration
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[models_models.LiveDeployment]

        :raises DeploymentSourceCannotExportResourceMarkings: The source does not have exports enabled for all effective markings on the deployed resource.
        :raises DeploymentSourceNotEnabledForComputeModules: The source is not enabled for use by Compute Modules.
        :raises DeploymentSourceNotImportedIntoProject: The source must be in, or imported into, the live deployment's project.
        :raises GpuTypeNotAvailable: The requested GPU type is not available. Use a GPU type that is available in the deployment's resource queue.
        :raises InvalidAdapterRuntimeConfiguration: The adapter runtime configuration overrides are invalid. See the reason for details.
        :raises InvalidGpuCount: The GPU count is invalid. The GPU count must be between 1 and the maximum allowed for the requested GPU type.
        :raises LiveDeploymentNotFound: The specified live deployment was not found.
        :raises LiveDeploymentSourcesCannotBeUpdatedWhileRunning: Sources can only be updated when the live deployment is disabled.
        :raises ReplaceLiveDeploymentPermissionDenied: Could not replace the LiveDeployment.
        :raises ReservedEnvironmentVariable: The provided environment variable name is reserved for use by the deployment runtime.
        :raises ThreadCountTooHigh: The specified thread count exceeds the maximum allowed value.
        :raises UnsupportedLiveDeployment: The Live Deployment type is not supported by the API.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="PUT",
                resource_path="/v2/models/liveDeployments/{liveDeploymentRid}",
                query_params={
                    "preview": preview,
                },
                path_params={
                    "liveDeploymentRid": live_deployment_rid,
                },
                header_params={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=models_models.ReplaceLiveDeploymentRequest(
                    runtime_configuration=runtime_configuration,
                ),
                response_type=models_models.LiveDeployment,
                request_timeout=request_timeout,
                throwable_errors={
                    "DeploymentSourceCannotExportResourceMarkings": models_errors.DeploymentSourceCannotExportResourceMarkings,
                    "DeploymentSourceNotEnabledForComputeModules": models_errors.DeploymentSourceNotEnabledForComputeModules,
                    "DeploymentSourceNotImportedIntoProject": models_errors.DeploymentSourceNotImportedIntoProject,
                    "GpuTypeNotAvailable": models_errors.GpuTypeNotAvailable,
                    "InvalidAdapterRuntimeConfiguration": models_errors.InvalidAdapterRuntimeConfiguration,
                    "InvalidGpuCount": models_errors.InvalidGpuCount,
                    "LiveDeploymentNotFound": models_errors.LiveDeploymentNotFound,
                    "LiveDeploymentSourcesCannotBeUpdatedWhileRunning": models_errors.LiveDeploymentSourcesCannotBeUpdatedWhileRunning,
                    "ReplaceLiveDeploymentPermissionDenied": models_errors.ReplaceLiveDeploymentPermissionDenied,
                    "ReservedEnvironmentVariable": models_errors.ReservedEnvironmentVariable,
                    "ThreadCountTooHigh": models_errors.ThreadCountTooHigh,
                    "UnsupportedLiveDeployment": models_errors.UnsupportedLiveDeployment,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def start(
        self,
        live_deployment_rid: models_models.LiveDeploymentRid,
        *,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[None]:
        """
        Starts the live deployment. If the deployment is already starting or running, this operation has no effect.


        Required scopes: [api:models-write]

        :param live_deployment_rid:
        :type live_deployment_rid: LiveDeploymentRid
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[None]

        :raises LiveDeploymentNotFound: The specified live deployment was not found.
        :raises StartLiveDeploymentPermissionDenied: Could not start the LiveDeployment.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/models/liveDeployments/{liveDeploymentRid}/start",
                query_params={
                    "preview": preview,
                },
                path_params={
                    "liveDeploymentRid": live_deployment_rid,
                },
                header_params={},
                body=None,
                response_type=None,
                request_timeout=request_timeout,
                throwable_errors={
                    "LiveDeploymentNotFound": models_errors.LiveDeploymentNotFound,
                    "StartLiveDeploymentPermissionDenied": models_errors.StartLiveDeploymentPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def transform_json(
        self,
        live_deployment_rid: models_models.LiveDeploymentRid,
        *,
        input: typing.Dict[str, typing.Any],
        attribution: typing.Optional[core_models.Attribution] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        trace_parent: typing.Optional[core_models.TraceParent] = None,
        trace_state: typing.Optional[core_models.TraceState] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[models_models.TransformLiveDeploymentResponse]:
        """
        Performs inference on the live deployment.


        Required scopes: [api:models-execute]

        :param live_deployment_rid:
        :type live_deployment_rid: LiveDeploymentRid
        :param input: The input data for the model inference. The structure should match the model's transform API specification, where each key is an input name and the value is the corresponding input data.
        :type input: Dict[str, Any]
        :param attribution:
        :type attribution: Optional[Attribution]
        :param preview: Enables the use of preview functionality.
        :type preview: Optional[PreviewMode]
        :param trace_parent:
        :type trace_parent: Optional[TraceParent]
        :param trace_state:
        :type trace_state: Optional[TraceState]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[models_models.TransformLiveDeploymentResponse]

        :raises InferenceFailure: The inference request failed due to a model execution error or unexpected internal issue. This typically indicates a problem with the model itself rather than the input data.
        :raises InferenceInvalidInput: The inference request contains invalid input data that does not match the model's API specification. Check the error type for specific validation failure details.
        :raises InferenceTimeout: The live deployment took longer than 5 minutes to respond to the inference request. This typically indicates the model execution is taking too long or the deployment is under heavy load.
        :raises LiveDeploymentNotFound: The specified live deployment was not found.
        :raises TransformJsonLiveDeploymentPermissionDenied: Could not transformJson the LiveDeployment.
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/models/liveDeployments/{liveDeploymentRid}/transformJson",
                query_params={
                    "preview": preview,
                },
                path_params={
                    "liveDeploymentRid": live_deployment_rid,
                },
                header_params={
                    "attribution": attribution,
                    "traceParent": trace_parent,
                    "traceState": trace_state,
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=models_models.TransformJsonLiveDeploymentRequest(
                    input=input,
                ),
                response_type=models_models.TransformLiveDeploymentResponse,
                request_timeout=request_timeout,
                throwable_errors={
                    "InferenceFailure": models_errors.InferenceFailure,
                    "InferenceInvalidInput": models_errors.InferenceInvalidInput,
                    "InferenceTimeout": models_errors.InferenceTimeout,
                    "LiveDeploymentNotFound": models_errors.LiveDeploymentNotFound,
                    "TransformJsonLiveDeploymentPermissionDenied": models_errors.TransformJsonLiveDeploymentPermissionDenied,
                },
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _AsyncLiveDeploymentClientRaw:
    def __init__(self, client: AsyncLiveDeploymentClient) -> None:
        def create(_: models_models.LiveDeployment): ...
        def disable(_: None): ...
        def get(_: models_models.LiveDeployment): ...
        def list(_: models_models.ListLiveDeploymentsResponse): ...
        def replace(_: models_models.LiveDeployment): ...
        def start(_: None): ...
        def transform_json(_: models_models.TransformLiveDeploymentResponse): ...

        self.create = core.async_with_raw_response(create, client.create)
        self.disable = core.async_with_raw_response(disable, client.disable)
        self.get = core.async_with_raw_response(get, client.get)
        self.list = core.async_with_raw_response(list, client.list)
        self.replace = core.async_with_raw_response(replace, client.replace)
        self.start = core.async_with_raw_response(start, client.start)
        self.transform_json = core.async_with_raw_response(transform_json, client.transform_json)


class _AsyncLiveDeploymentClientStreaming:
    def __init__(self, client: AsyncLiveDeploymentClient) -> None:
        def create(_: models_models.LiveDeployment): ...
        def get(_: models_models.LiveDeployment): ...
        def list(_: models_models.ListLiveDeploymentsResponse): ...
        def replace(_: models_models.LiveDeployment): ...
        def transform_json(_: models_models.TransformLiveDeploymentResponse): ...

        self.create = core.async_with_streaming_response(create, client.create)
        self.get = core.async_with_streaming_response(get, client.get)
        self.list = core.async_with_streaming_response(list, client.list)
        self.replace = core.async_with_streaming_response(replace, client.replace)
        self.transform_json = core.async_with_streaming_response(
            transform_json, client.transform_json
        )
