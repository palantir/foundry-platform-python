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


class OntologyObjectSetClient:
    """
    The API client for the OntologyObjectSet Resource.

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

        self.with_streaming_response = _OntologyObjectSetClientStreaming(self)
        self.with_raw_response = _OntologyObjectSetClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def aggregate(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        *,
        aggregation: typing.List[ontologies_models.AggregationV2],
        group_by: typing.List[ontologies_models.AggregationGroupByV2],
        object_set: ontologies_models.ObjectSet,
        accuracy: typing.Optional[ontologies_models.AggregationAccuracyRequest] = None,
        branch: typing.Optional[core_models.FoundryBranch] = None,
        execute_in_memory_only: typing.Optional[bool] = None,
        include_compute_usage: typing.Optional[core_models.IncludeComputeUsage] = None,
        scenario_rid: typing.Optional[ontologies_models.OntologyScenarioRid] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        trace_parent: typing.Optional[core_models.TraceParent] = None,
        trace_state: typing.Optional[core_models.TraceState] = None,
        transaction_id: typing.Optional[ontologies_models.OntologyTransactionId] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> ontologies_models.AggregateObjectsResponseV2:
        """
        Aggregates the ontology objects present in the `ObjectSet` from the provided object set definition.


        Required scopes: [api:ontologies-read]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param aggregation:
        :type aggregation: List[AggregationV2]
        :param group_by:
        :type group_by: List[AggregationGroupByV2]
        :param object_set:
        :type object_set: ObjectSet
        :param accuracy:
        :type accuracy: Optional[AggregationAccuracyRequest]
        :param branch: The Foundry branch to aggregate the objects from. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param execute_in_memory_only: If true, the request fails with an error when it cannot be computed in-memory. Use this to opt into fast failure on requests that would otherwise require heavier computation.  Defaults to false.
        :type execute_in_memory_only: Optional[bool]
        :param include_compute_usage:
        :type include_compute_usage: Optional[IncludeComputeUsage]
        :param scenario_rid: The resource identifier of an ontology scenario to aggregate the objects on.
        :type scenario_rid: Optional[OntologyScenarioRid]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The package version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param trace_parent: The W3C trace parent header included in the request.
        :type trace_parent: Optional[TraceParent]
        :param trace_state: The W3C trace state header included in the request.
        :type trace_state: Optional[TraceState]
        :param transaction_id: The ID of an Ontology transaction to read from. Transactions are an experimental feature and all workflows may not be supported.
        :type transaction_id: Optional[OntologyTransactionId]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: ontologies_models.AggregateObjectsResponseV2
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/objectSets/aggregate",
                query_params={
                    "branch": branch,
                    "executeInMemoryOnly": execute_in_memory_only,
                    "scenarioRid": scenario_rid,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                    "transactionId": transaction_id,
                },
                path_params={
                    "ontology": ontology,
                },
                header_params={
                    "traceParent": trace_parent,
                    "traceState": trace_state,
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.AggregateObjectSetRequestV2(
                    aggregation=aggregation,
                    object_set=object_set,
                    group_by=group_by,
                    accuracy=accuracy,
                    include_compute_usage=include_compute_usage,
                ),
                response_type=ontologies_models.AggregateObjectsResponseV2,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def aggregate_nested(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        *,
        aggregation: ontologies_models.NestedAggregation,
        object_set: ontologies_models.ObjectSet,
        accuracy: typing.Optional[ontologies_models.AggregationAccuracyRequest] = None,
        branch: typing.Optional[core_models.FoundryBranch] = None,
        include_compute_usage: typing.Optional[core_models.IncludeComputeUsage] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        scenario_rid: typing.Optional[ontologies_models.OntologyScenarioRid] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        trace_parent: typing.Optional[core_models.TraceParent] = None,
        trace_state: typing.Optional[core_models.TraceState] = None,
        transaction_id: typing.Optional[ontologies_models.OntologyTransactionId] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> ontologies_models.AggregateObjectSetNestedResponse:
        """
        Aggregates the ontology objects present in the `ObjectSet` from the provided object set definition, using a
        tree of named metrics and sub-aggregations.

        Metrics at the root of the aggregation are computed over the entire object set. Each sub-aggregation divides
        the objects of its parent bucket into buckets, and computes its own metrics and nested sub-aggregations for
        each bucket. Sibling sub-aggregations are computed independently over the same parent bucket. Each
        sub-aggregation can order its buckets by key or by one of its own metrics. The response mirrors the structure
        of the request.

        If a sub-aggregation's `bucketBy` sets `includeNullValues`, objects with a null key are returned in the
        sub-aggregation's `nullValueBucket` rather than in `buckets`.

        By default, the request fails if any sub-aggregation cannot be computed accurately. If `accuracy` is
        `ALLOW_APPROXIMATE`, results may be approximate. Accuracy is reported per sub-aggregation:
        each sub-aggregation result reports its own `accuracy` and `excludedItems`, so callers can tell which
        sub-aggregations are approximate.


        Required scopes: [api:ontologies-read]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param aggregation:
        :type aggregation: NestedAggregation
        :param object_set:
        :type object_set: ObjectSet
        :param accuracy:
        :type accuracy: Optional[AggregationAccuracyRequest]
        :param branch: The Foundry branch to aggregate the objects from. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param include_compute_usage:
        :type include_compute_usage: Optional[IncludeComputeUsage]
        :param preview: A boolean flag that, when set to true, enables the use of beta features in preview mode.
        :type preview: Optional[PreviewMode]
        :param scenario_rid: The resource identifier of an ontology scenario to aggregate the objects on.
        :type scenario_rid: Optional[OntologyScenarioRid]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The package version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param trace_parent: The W3C trace parent header included in the request.
        :type trace_parent: Optional[TraceParent]
        :param trace_state: The W3C trace state header included in the request.
        :type trace_state: Optional[TraceState]
        :param transaction_id: The ID of an Ontology transaction to read from. Transactions are an experimental feature and all workflows may not be supported.
        :type transaction_id: Optional[OntologyTransactionId]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: ontologies_models.AggregateObjectSetNestedResponse
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/objectSets/aggregateNested",
                query_params={
                    "branch": branch,
                    "preview": preview,
                    "scenarioRid": scenario_rid,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                    "transactionId": transaction_id,
                },
                path_params={
                    "ontology": ontology,
                },
                header_params={
                    "traceParent": trace_parent,
                    "traceState": trace_state,
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.AggregateObjectSetNestedRequest(
                    object_set=object_set,
                    aggregation=aggregation,
                    accuracy=accuracy,
                    include_compute_usage=include_compute_usage,
                ),
                response_type=ontologies_models.AggregateObjectSetNestedResponse,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def create_temporary(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        *,
        object_set: ontologies_models.ObjectSet,
        branch: typing.Optional[core_models.FoundryBranch] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        trace_parent: typing.Optional[core_models.TraceParent] = None,
        trace_state: typing.Optional[core_models.TraceState] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> ontologies_models.CreateTemporaryObjectSetResponseV2:
        """
        Creates a temporary `ObjectSet` from the given definition. This `ObjectSet` expires after one hour.


        Required scopes: [api:ontologies-read, api:ontologies-write]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param object_set:
        :type object_set: ObjectSet
        :param branch: The Foundry branch to reference. If not specified, the default branch will be used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param preview: A boolean flag that, when set to true, enables the use of beta features in preview mode.
        :type preview: Optional[PreviewMode]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The package version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param trace_parent: The W3C trace parent header included in the request.
        :type trace_parent: Optional[TraceParent]
        :param trace_state: The W3C trace state header included in the request.
        :type trace_state: Optional[TraceState]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: ontologies_models.CreateTemporaryObjectSetResponseV2
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/objectSets/createTemporary",
                query_params={
                    "branch": branch,
                    "preview": preview,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                },
                path_params={
                    "ontology": ontology,
                },
                header_params={
                    "traceParent": trace_parent,
                    "traceState": trace_state,
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.CreateTemporaryObjectSetRequestV2(
                    object_set=object_set,
                ),
                response_type=ontologies_models.CreateTemporaryObjectSetResponseV2,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def get(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        object_set_rid: ontologies_models.ObjectSetRid,
        *,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> ontologies_models.ObjectSet:
        """
        Gets the definition of the `ObjectSet` with the given RID.


        Required scopes: []

        :param ontology:
        :type ontology: OntologyIdentifier
        :param object_set_rid: The RID of the object set.
        :type object_set_rid: ObjectSetRid
        :param preview: A boolean flag that, when set to true, enables the use of beta features in preview mode.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: ontologies_models.ObjectSet
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/ontologies/{ontology}/objectSets/{objectSetRid}",
                query_params={
                    "preview": preview,
                },
                path_params={
                    "ontology": ontology,
                    "objectSetRid": object_set_rid,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=ontologies_models.ObjectSet,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def load(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        *,
        object_set: ontologies_models.ObjectSet,
        select: typing.List[ontologies_models.SelectedPropertyApiName],
        branch: typing.Optional[core_models.FoundryBranch] = None,
        default_load_level: typing.Optional[ontologies_models.PropertyLoadLevel] = None,
        exclude_rid: typing.Optional[bool] = None,
        execute_in_memory_only: typing.Optional[bool] = None,
        include_compute_usage: typing.Optional[core_models.IncludeComputeUsage] = None,
        load_ontology_defined_derived_properties: typing.Optional[bool] = None,
        load_property_securities: typing.Optional[bool] = None,
        order_by: typing.Optional[ontologies_models.SearchOrderByV2] = None,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        reference_signing_options: typing.Optional[
            ontologies_models.ReferenceSigningOptions
        ] = None,
        scenario_rid: typing.Optional[ontologies_models.OntologyScenarioRid] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        select_v2: typing.Optional[typing.List[ontologies_models.PropertyIdentifier]] = None,
        snapshot: typing.Optional[bool] = None,
        trace_parent: typing.Optional[core_models.TraceParent] = None,
        trace_state: typing.Optional[core_models.TraceState] = None,
        transaction_id: typing.Optional[ontologies_models.OntologyTransactionId] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> ontologies_models.LoadObjectSetResponseV2:
        """
        Load the ontology objects present in the `ObjectSet` from the provided object set definition.

        For Object Storage V1 backed objects, this endpoint returns a maximum of 10,000 objects. After 10,000 objects have been returned and if more objects
        are available, attempting to load another page will result in an `ObjectsExceededLimit` error being returned. There is no limit on Object Storage V2 backed objects.

        Note that null value properties will not be returned.

        Vector properties will not be returned unless included in the `select` parameter.

        The `pageSize` parameter is a maximum. A page may contain fewer objects than requested if the
        objects in the page are large enough to reach an internal memory limit; this does not indicate
        that there are no more results. As long as the response contains a `nextPageToken`, the remaining
        objects can be retrieved by requesting subsequent pages.


        Required scopes: [api:ontologies-read]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param object_set:
        :type object_set: ObjectSet
        :param select:
        :type select: List[SelectedPropertyApiName]
        :param branch: The Foundry branch to load the object set from. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param default_load_level:
        :type default_load_level: Optional[PropertyLoadLevel]
        :param exclude_rid: A flag to exclude the retrieval of the `__rid` property. Setting this to true may improve performance of this endpoint for object types in OSV2.
        :type exclude_rid: Optional[bool]
        :param execute_in_memory_only: If true, the request fails with an error when it cannot be computed in-memory. Use this to opt into fast failure on requests that would otherwise require heavier computation.  Defaults to false.
        :type execute_in_memory_only: Optional[bool]
        :param include_compute_usage:
        :type include_compute_usage: Optional[IncludeComputeUsage]
        :param load_ontology_defined_derived_properties: A flag to load ontology-defined derived properties (OTDPs) in the response. Defaults to false. Only applies when no explicit property selection (`select`/`selectV2`) is provided; when specific properties are selected, this flag has no effect and the selected properties are always returned.  This feature is experimental and not yet generally available.
        :type load_ontology_defined_derived_properties: Optional[bool]
        :param load_property_securities: A flag to load the securities for all properties. Setting this flag to true will return a list of securities in the `propertySecurities` field of the response. Returned objects will return all properties as Secured Property Values, which provide the property data as well an index into the `propertySecurities` list. This feature is experimental and not yet generally available.
        :type load_property_securities: Optional[bool]
        :param order_by:
        :type order_by: Optional[SearchOrderByV2]
        :param page_size:
        :type page_size: Optional[PageSize]
        :param page_token:
        :type page_token: Optional[PageToken]
        :param reference_signing_options:
        :type reference_signing_options: Optional[ReferenceSigningOptions]
        :param scenario_rid: The resource identifier of an ontology scenario to load the object set from.
        :type scenario_rid: Optional[OntologyScenarioRid]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The package version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param select_v2: The identifiers of the properties to include in the response. Only selectV2 or select should be populated, but not both.
        :type select_v2: Optional[List[PropertyIdentifier]]
        :param snapshot: A flag to use snapshot consistency when paging. Setting this to true will give you a consistent view from before you start paging through the results, ensuring you do not get duplicate or missing items. Setting this to false will let new results enter as you page, but you may encounter duplicate or missing items. This defaults to false if not specified, which means you will always get the latest results.
        :type snapshot: Optional[bool]
        :param trace_parent: The W3C trace parent header included in the request.
        :type trace_parent: Optional[TraceParent]
        :param trace_state: The W3C trace state header included in the request.
        :type trace_state: Optional[TraceState]
        :param transaction_id: The ID of an Ontology transaction to read from. Transactions are an experimental feature and all workflows may not be supported.
        :type transaction_id: Optional[OntologyTransactionId]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: ontologies_models.LoadObjectSetResponseV2
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/objectSets/loadObjects",
                query_params={
                    "branch": branch,
                    "executeInMemoryOnly": execute_in_memory_only,
                    "scenarioRid": scenario_rid,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                    "transactionId": transaction_id,
                },
                path_params={
                    "ontology": ontology,
                },
                header_params={
                    "traceParent": trace_parent,
                    "traceState": trace_state,
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.LoadObjectSetRequestV2(
                    object_set=object_set,
                    order_by=order_by,
                    select=select,
                    select_v2=select_v2,
                    default_load_level=default_load_level,
                    load_ontology_defined_derived_properties=load_ontology_defined_derived_properties,
                    page_token=page_token,
                    page_size=page_size,
                    exclude_rid=exclude_rid,
                    load_property_securities=load_property_securities,
                    snapshot=snapshot,
                    include_compute_usage=include_compute_usage,
                    reference_signing_options=reference_signing_options,
                ),
                response_type=ontologies_models.LoadObjectSetResponseV2,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def load_links(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        *,
        links: typing.List[ontologies_models.LinkTypeApiName],
        object_set: ontologies_models.ObjectSet,
        branch: typing.Optional[core_models.FoundryBranch] = None,
        execute_in_memory_only: typing.Optional[bool] = None,
        include_compute_usage: typing.Optional[core_models.IncludeComputeUsage] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        trace_parent: typing.Optional[core_models.TraceParent] = None,
        trace_state: typing.Optional[core_models.TraceState] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> ontologies_models.LoadObjectSetLinksResponseV2:
        """
        Loads the specified links from the defined object set.

        Links are defined as a link type API name and object locators for the source and target objects
        where only the `__primaryKey` and `__apiName` properties are loaded.

        Links are grouped by source object locator; however, the links for a given source object may be
        split over multiple entries with the same source object locator.

        Please keep these limitations in mind:
        - Links returned may be stale. For example, primary keys returned by this endpoint may not exist anymore.
        - This endpoint requests links for 1,000 objects at a time. If, for any page of 1,000 objects, there are more
          than 100,000 links present, results are limited to 100,000 links and should be considered partial.
        - This endpoint does not support OSv1 links and will return an error if links provided are backed by OSv1.
        - This endpoint currently does not support interface object sets or interface links, but support will be added in the near future.


        Required scopes: [api:ontologies-read]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param links:
        :type links: List[LinkTypeApiName]
        :param object_set:
        :type object_set: ObjectSet
        :param branch: The Foundry branch to aggregate the objects from. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param execute_in_memory_only: If true, the request fails with an error when it cannot be computed in-memory. Use this to opt into fast failure on requests that would otherwise require heavier computation.  Defaults to false.
        :type execute_in_memory_only: Optional[bool]
        :param include_compute_usage:
        :type include_compute_usage: Optional[IncludeComputeUsage]
        :param page_token:
        :type page_token: Optional[PageToken]
        :param preview: A boolean flag that, when set to true, enables the use of beta features in preview mode.
        :type preview: Optional[PreviewMode]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The package version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param trace_parent: The W3C trace parent header included in the request.
        :type trace_parent: Optional[TraceParent]
        :param trace_state: The W3C trace state header included in the request.
        :type trace_state: Optional[TraceState]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: ontologies_models.LoadObjectSetLinksResponseV2
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/objectSets/loadLinks",
                query_params={
                    "branch": branch,
                    "executeInMemoryOnly": execute_in_memory_only,
                    "preview": preview,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                },
                path_params={
                    "ontology": ontology,
                },
                header_params={
                    "traceParent": trace_parent,
                    "traceState": trace_state,
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.LoadObjectSetLinksRequestV2(
                    object_set=object_set,
                    links=links,
                    page_token=page_token,
                    include_compute_usage=include_compute_usage,
                ),
                response_type=ontologies_models.LoadObjectSetLinksResponseV2,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def load_multiple_object_types(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        *,
        object_set: ontologies_models.ObjectSet,
        select: typing.List[ontologies_models.SelectedPropertyApiName],
        branch: typing.Optional[core_models.FoundryBranch] = None,
        default_load_level: typing.Optional[ontologies_models.PropertyLoadLevel] = None,
        exclude_rid: typing.Optional[bool] = None,
        execute_in_memory_only: typing.Optional[bool] = None,
        include_compute_usage: typing.Optional[core_models.IncludeComputeUsage] = None,
        load_ontology_defined_derived_properties: typing.Optional[bool] = None,
        load_property_securities: typing.Optional[bool] = None,
        order_by: typing.Optional[ontologies_models.SearchOrderByV2] = None,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        reference_signing_options: typing.Optional[
            ontologies_models.ReferenceSigningOptions
        ] = None,
        scenario_rid: typing.Optional[ontologies_models.OntologyScenarioRid] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        select_v2: typing.Optional[typing.List[ontologies_models.PropertyIdentifier]] = None,
        snapshot: typing.Optional[bool] = None,
        trace_parent: typing.Optional[core_models.TraceParent] = None,
        trace_state: typing.Optional[core_models.TraceState] = None,
        transaction_id: typing.Optional[ontologies_models.OntologyTransactionId] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> ontologies_models.LoadObjectSetV2MultipleObjectTypesResponse:
        """
        Load the ontology objects present in the `ObjectSet` from the provided object set definition. The resulting
        objects may be scoped to an object type, in which all the selected properties on the object type are returned, or scoped
        to an interface, in which only the object type properties that implement the properties of any interfaces in its
        scope are returned. For objects that are scoped to an interface in the result, a mapping from interface to
        object implementation is returned in order to interpret the objects as the interfaces that they implement.

        For Object Storage V1 backed objects, this endpoint returns a maximum of 10,000 objects. After 10,000 objects have been returned and if more objects
        are available, attempting to load another page will result in an `ObjectsExceededLimit` error being returned. There is no limit on Object Storage V2 backed objects.

        Note that null value properties will not be returned. In addition, property metadata (rid, apiName, and primaryKey)
        will be prefixed with '$' instead of '__' as is the case in `loadObjects`.

        Vector properties will not be returned unless included in the `select` parameter.

        The `pageSize` parameter is a maximum. A page may contain fewer objects than requested if the
        objects in the page are large enough to reach an internal memory limit; this does not indicate
        that there are no more results. As long as the response contains a `nextPageToken`, the remaining
        objects can be retrieved by requesting subsequent pages.


        Required scopes: [api:ontologies-read]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param object_set:
        :type object_set: ObjectSet
        :param select:
        :type select: List[SelectedPropertyApiName]
        :param branch: The Foundry branch to load the object set for multiple object types. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param default_load_level:
        :type default_load_level: Optional[PropertyLoadLevel]
        :param exclude_rid: A flag to exclude the retrieval of the `$rid` property. Setting this to true may improve performance of this endpoint for object types in OSV2.
        :type exclude_rid: Optional[bool]
        :param execute_in_memory_only: If true, the request fails with an error when it cannot be computed in-memory. Use this to opt into fast failure on requests that would otherwise require heavier computation.  Defaults to false.
        :type execute_in_memory_only: Optional[bool]
        :param include_compute_usage:
        :type include_compute_usage: Optional[IncludeComputeUsage]
        :param load_ontology_defined_derived_properties: A flag to load ontology-defined derived properties (OTDPs) in the response. Defaults to false. Only applies when no explicit property selection (`select`/`selectV2`) is provided; when specific properties are selected, this flag has no effect and the selected properties are always returned.  This flag does not affect interface properties that are implemented by an OTDP on an object type; those are always returned regardless of this flag.  This feature is experimental and not yet generally available.
        :type load_ontology_defined_derived_properties: Optional[bool]
        :param load_property_securities: A flag to load the securities for all properties. Setting this flag to true will return a list of securities in the `propertySecurities` field of the response. Returned objects will return all properties as Secured Property Values, which provide the property data as well an index into the `propertySecurities` list. This feature is experimental and not yet generally available.
        :type load_property_securities: Optional[bool]
        :param order_by:
        :type order_by: Optional[SearchOrderByV2]
        :param page_size:
        :type page_size: Optional[PageSize]
        :param page_token:
        :type page_token: Optional[PageToken]
        :param preview: A boolean flag that, when set to true, enables the use of beta features in preview mode.
        :type preview: Optional[PreviewMode]
        :param reference_signing_options:
        :type reference_signing_options: Optional[ReferenceSigningOptions]
        :param scenario_rid: The resource identifier of an ontology scenario to load the object set from.
        :type scenario_rid: Optional[OntologyScenarioRid]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The package version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param select_v2: The identifiers of the properties to include in the response. Only selectV2 or select should be populated, but not both.
        :type select_v2: Optional[List[PropertyIdentifier]]
        :param snapshot: A flag to use snapshot consistency when paging. Setting this to true will give you a consistent view from before you start paging through the results, ensuring you do not get duplicate or missing items. Setting this to false will let new results enter as you page, but you may encounter duplicate or missing items. This defaults to false if not specified, which means you will always get the latest results.
        :type snapshot: Optional[bool]
        :param trace_parent: The W3C trace parent header included in the request.
        :type trace_parent: Optional[TraceParent]
        :param trace_state: The W3C trace state header included in the request.
        :type trace_state: Optional[TraceState]
        :param transaction_id: The ID of an Ontology transaction to read from. Transactions are an experimental feature and all workflows may not be supported.
        :type transaction_id: Optional[OntologyTransactionId]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: ontologies_models.LoadObjectSetV2MultipleObjectTypesResponse
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/objectSets/loadObjectsMultipleObjectTypes",
                query_params={
                    "branch": branch,
                    "executeInMemoryOnly": execute_in_memory_only,
                    "preview": preview,
                    "scenarioRid": scenario_rid,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                    "transactionId": transaction_id,
                },
                path_params={
                    "ontology": ontology,
                },
                header_params={
                    "traceParent": trace_parent,
                    "traceState": trace_state,
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.LoadObjectSetV2MultipleObjectTypesRequest(
                    object_set=object_set,
                    order_by=order_by,
                    select=select,
                    select_v2=select_v2,
                    default_load_level=default_load_level,
                    load_ontology_defined_derived_properties=load_ontology_defined_derived_properties,
                    page_token=page_token,
                    page_size=page_size,
                    exclude_rid=exclude_rid,
                    load_property_securities=load_property_securities,
                    snapshot=snapshot,
                    include_compute_usage=include_compute_usage,
                    reference_signing_options=reference_signing_options,
                ),
                response_type=ontologies_models.LoadObjectSetV2MultipleObjectTypesResponse,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def load_objects_or_interfaces(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        *,
        object_set: ontologies_models.ObjectSet,
        select: typing.List[ontologies_models.SelectedPropertyApiName],
        branch: typing.Optional[core_models.FoundryBranch] = None,
        default_load_level: typing.Optional[ontologies_models.PropertyLoadLevel] = None,
        exclude_rid: typing.Optional[bool] = None,
        execute_in_memory_only: typing.Optional[bool] = None,
        load_ontology_defined_derived_properties: typing.Optional[bool] = None,
        order_by: typing.Optional[ontologies_models.SearchOrderByV2] = None,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        reference_signing_options: typing.Optional[
            ontologies_models.ReferenceSigningOptions
        ] = None,
        scenario_rid: typing.Optional[ontologies_models.OntologyScenarioRid] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        select_v2: typing.Optional[typing.List[ontologies_models.PropertyIdentifier]] = None,
        snapshot: typing.Optional[bool] = None,
        trace_parent: typing.Optional[core_models.TraceParent] = None,
        trace_state: typing.Optional[core_models.TraceState] = None,
        transaction_id: typing.Optional[ontologies_models.OntologyTransactionId] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> ontologies_models.LoadObjectSetV2ObjectsOrInterfacesResponse:
        """
        Load the ontology objects present in the `ObjectSet` from the provided object set definition. If the requested
        object set contains interfaces and the object can be viewed as an interface, it will contain the properties
        defined by the interface. If not, it will contain the properties defined by its object type. This allows directly
        loading all objects of an interface where all objects are viewed as the interface, for example.

        Note that the result object set cannot contain a mix of objects with "interface" properties and "object type"
        properties. Attempting to load an object set like this will result in an error.

        If an object in the result can be viewed as more than one interface, the request fails with an
        `UnsupportedObjectSet` error. For example, this happens when the object set intersects two interfaces that the
        object implements, or intersects an interface with a saved object set defined over a different interface. To
        load these objects, use `loadObjectsMultipleObjectTypes` instead. It returns each object with its object type
        properties, along with a mapping from each interface's properties to the object type's properties.

        For Object Storage V1 backed objects, this endpoint returns a maximum of 10,000 objects. After 10,000 objects have been returned and if more objects
        are available, attempting to load another page will result in an `ObjectsExceededLimit` error being returned. There is no limit on Object Storage V2 backed objects.

        Note that null value properties will not be returned. In addition, property metadata (rid, apiName, and primaryKey)
        will be prefixed with '$' instead of '__' as is the case in `/loadObjects`.

        Vector properties will not be returned unless included in the `select` parameter.

        The `pageSize` parameter is a maximum. A page may contain fewer objects than requested if the
        objects in the page are large enough to reach an internal memory limit; this does not indicate
        that there are no more results. As long as the response contains a `nextPageToken`, the remaining
        objects can be retrieved by requesting subsequent pages.


        Required scopes: [api:ontologies-read]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param object_set:
        :type object_set: ObjectSet
        :param select:
        :type select: List[SelectedPropertyApiName]
        :param branch: The Foundry branch to load the objects or interfaces from. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param default_load_level:
        :type default_load_level: Optional[PropertyLoadLevel]
        :param exclude_rid: A flag to exclude the retrieval of the `$rid` property. Setting this to true may improve performance of this endpoint for object types in OSV2.
        :type exclude_rid: Optional[bool]
        :param execute_in_memory_only: If true, the request fails with an error when it cannot be computed in-memory. Use this to opt into fast failure on requests that would otherwise require heavier computation.  Defaults to false.
        :type execute_in_memory_only: Optional[bool]
        :param load_ontology_defined_derived_properties: A flag to load ontology-defined derived properties (OTDPs) in the response. Defaults to false. Only applies when no explicit property selection (`select`/`selectV2`) is provided; when specific properties are selected, this flag has no effect and the selected properties are always returned.  This flag does not affect interface properties that are implemented by an OTDP on an object type; those are always returned regardless of this flag.  This feature is experimental and not yet generally available.
        :type load_ontology_defined_derived_properties: Optional[bool]
        :param order_by:
        :type order_by: Optional[SearchOrderByV2]
        :param page_size:
        :type page_size: Optional[PageSize]
        :param page_token:
        :type page_token: Optional[PageToken]
        :param preview: A boolean flag that, when set to true, enables the use of beta features in preview mode.
        :type preview: Optional[PreviewMode]
        :param reference_signing_options:
        :type reference_signing_options: Optional[ReferenceSigningOptions]
        :param scenario_rid: The resource identifier of an ontology scenario to load the objects or interfaces from.
        :type scenario_rid: Optional[OntologyScenarioRid]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The package version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param select_v2: The identifiers of the properties to include in the response. Only selectV2 or select should be populated, but not both.
        :type select_v2: Optional[List[PropertyIdentifier]]
        :param snapshot: A flag to use snapshot consistency when paging. Setting this to true will give you a consistent view from before you start paging through the results, ensuring you do not get duplicate or missing items. Setting this to false will let new results enter as you page, but you may encounter duplicate or missing items. This defaults to false if not specified, which means you will always get the latest results.
        :type snapshot: Optional[bool]
        :param trace_parent: The W3C trace parent header included in the request.
        :type trace_parent: Optional[TraceParent]
        :param trace_state: The W3C trace state header included in the request.
        :type trace_state: Optional[TraceState]
        :param transaction_id: The ID of an Ontology transaction to read from. Transactions are an experimental feature and all workflows may not be supported.
        :type transaction_id: Optional[OntologyTransactionId]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: ontologies_models.LoadObjectSetV2ObjectsOrInterfacesResponse
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/objectSets/loadObjectsOrInterfaces",
                query_params={
                    "branch": branch,
                    "executeInMemoryOnly": execute_in_memory_only,
                    "preview": preview,
                    "scenarioRid": scenario_rid,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                    "transactionId": transaction_id,
                },
                path_params={
                    "ontology": ontology,
                },
                header_params={
                    "traceParent": trace_parent,
                    "traceState": trace_state,
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.LoadObjectSetV2ObjectsOrInterfacesRequest(
                    object_set=object_set,
                    order_by=order_by,
                    select=select,
                    select_v2=select_v2,
                    default_load_level=default_load_level,
                    load_ontology_defined_derived_properties=load_ontology_defined_derived_properties,
                    page_token=page_token,
                    page_size=page_size,
                    exclude_rid=exclude_rid,
                    snapshot=snapshot,
                    reference_signing_options=reference_signing_options,
                ),
                response_type=ontologies_models.LoadObjectSetV2ObjectsOrInterfacesResponse,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _OntologyObjectSetClientRaw:
    def __init__(self, client: OntologyObjectSetClient) -> None:
        def aggregate(_: ontologies_models.AggregateObjectsResponseV2): ...
        def aggregate_nested(_: ontologies_models.AggregateObjectSetNestedResponse): ...
        def create_temporary(_: ontologies_models.CreateTemporaryObjectSetResponseV2): ...
        def get(_: ontologies_models.ObjectSet): ...
        def load(_: ontologies_models.LoadObjectSetResponseV2): ...
        def load_links(_: ontologies_models.LoadObjectSetLinksResponseV2): ...
        def load_multiple_object_types(
            _: ontologies_models.LoadObjectSetV2MultipleObjectTypesResponse,
        ): ...
        def load_objects_or_interfaces(
            _: ontologies_models.LoadObjectSetV2ObjectsOrInterfacesResponse,
        ): ...

        self.aggregate = core.with_raw_response(aggregate, client.aggregate)
        self.aggregate_nested = core.with_raw_response(aggregate_nested, client.aggregate_nested)
        self.create_temporary = core.with_raw_response(create_temporary, client.create_temporary)
        self.get = core.with_raw_response(get, client.get)
        self.load = core.with_raw_response(load, client.load)
        self.load_links = core.with_raw_response(load_links, client.load_links)
        self.load_multiple_object_types = core.with_raw_response(
            load_multiple_object_types, client.load_multiple_object_types
        )
        self.load_objects_or_interfaces = core.with_raw_response(
            load_objects_or_interfaces, client.load_objects_or_interfaces
        )


class _OntologyObjectSetClientStreaming:
    def __init__(self, client: OntologyObjectSetClient) -> None:
        def aggregate(_: ontologies_models.AggregateObjectsResponseV2): ...
        def aggregate_nested(_: ontologies_models.AggregateObjectSetNestedResponse): ...
        def create_temporary(_: ontologies_models.CreateTemporaryObjectSetResponseV2): ...
        def get(_: ontologies_models.ObjectSet): ...
        def load(_: ontologies_models.LoadObjectSetResponseV2): ...
        def load_links(_: ontologies_models.LoadObjectSetLinksResponseV2): ...
        def load_multiple_object_types(
            _: ontologies_models.LoadObjectSetV2MultipleObjectTypesResponse,
        ): ...
        def load_objects_or_interfaces(
            _: ontologies_models.LoadObjectSetV2ObjectsOrInterfacesResponse,
        ): ...

        self.aggregate = core.with_streaming_response(aggregate, client.aggregate)
        self.aggregate_nested = core.with_streaming_response(
            aggregate_nested, client.aggregate_nested
        )
        self.create_temporary = core.with_streaming_response(
            create_temporary, client.create_temporary
        )
        self.get = core.with_streaming_response(get, client.get)
        self.load = core.with_streaming_response(load, client.load)
        self.load_links = core.with_streaming_response(load_links, client.load_links)
        self.load_multiple_object_types = core.with_streaming_response(
            load_multiple_object_types, client.load_multiple_object_types
        )
        self.load_objects_or_interfaces = core.with_streaming_response(
            load_objects_or_interfaces, client.load_objects_or_interfaces
        )


class AsyncOntologyObjectSetClient:
    """
    The API client for the OntologyObjectSet Resource.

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

        self.with_streaming_response = _AsyncOntologyObjectSetClientStreaming(self)
        self.with_raw_response = _AsyncOntologyObjectSetClientRaw(self)

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def aggregate(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        *,
        aggregation: typing.List[ontologies_models.AggregationV2],
        group_by: typing.List[ontologies_models.AggregationGroupByV2],
        object_set: ontologies_models.ObjectSet,
        accuracy: typing.Optional[ontologies_models.AggregationAccuracyRequest] = None,
        branch: typing.Optional[core_models.FoundryBranch] = None,
        execute_in_memory_only: typing.Optional[bool] = None,
        include_compute_usage: typing.Optional[core_models.IncludeComputeUsage] = None,
        scenario_rid: typing.Optional[ontologies_models.OntologyScenarioRid] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        trace_parent: typing.Optional[core_models.TraceParent] = None,
        trace_state: typing.Optional[core_models.TraceState] = None,
        transaction_id: typing.Optional[ontologies_models.OntologyTransactionId] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[ontologies_models.AggregateObjectsResponseV2]:
        """
        Aggregates the ontology objects present in the `ObjectSet` from the provided object set definition.


        Required scopes: [api:ontologies-read]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param aggregation:
        :type aggregation: List[AggregationV2]
        :param group_by:
        :type group_by: List[AggregationGroupByV2]
        :param object_set:
        :type object_set: ObjectSet
        :param accuracy:
        :type accuracy: Optional[AggregationAccuracyRequest]
        :param branch: The Foundry branch to aggregate the objects from. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param execute_in_memory_only: If true, the request fails with an error when it cannot be computed in-memory. Use this to opt into fast failure on requests that would otherwise require heavier computation.  Defaults to false.
        :type execute_in_memory_only: Optional[bool]
        :param include_compute_usage:
        :type include_compute_usage: Optional[IncludeComputeUsage]
        :param scenario_rid: The resource identifier of an ontology scenario to aggregate the objects on.
        :type scenario_rid: Optional[OntologyScenarioRid]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The package version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param trace_parent: The W3C trace parent header included in the request.
        :type trace_parent: Optional[TraceParent]
        :param trace_state: The W3C trace state header included in the request.
        :type trace_state: Optional[TraceState]
        :param transaction_id: The ID of an Ontology transaction to read from. Transactions are an experimental feature and all workflows may not be supported.
        :type transaction_id: Optional[OntologyTransactionId]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[ontologies_models.AggregateObjectsResponseV2]
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/objectSets/aggregate",
                query_params={
                    "branch": branch,
                    "executeInMemoryOnly": execute_in_memory_only,
                    "scenarioRid": scenario_rid,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                    "transactionId": transaction_id,
                },
                path_params={
                    "ontology": ontology,
                },
                header_params={
                    "traceParent": trace_parent,
                    "traceState": trace_state,
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.AggregateObjectSetRequestV2(
                    aggregation=aggregation,
                    object_set=object_set,
                    group_by=group_by,
                    accuracy=accuracy,
                    include_compute_usage=include_compute_usage,
                ),
                response_type=ontologies_models.AggregateObjectsResponseV2,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def aggregate_nested(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        *,
        aggregation: ontologies_models.NestedAggregation,
        object_set: ontologies_models.ObjectSet,
        accuracy: typing.Optional[ontologies_models.AggregationAccuracyRequest] = None,
        branch: typing.Optional[core_models.FoundryBranch] = None,
        include_compute_usage: typing.Optional[core_models.IncludeComputeUsage] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        scenario_rid: typing.Optional[ontologies_models.OntologyScenarioRid] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        trace_parent: typing.Optional[core_models.TraceParent] = None,
        trace_state: typing.Optional[core_models.TraceState] = None,
        transaction_id: typing.Optional[ontologies_models.OntologyTransactionId] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[ontologies_models.AggregateObjectSetNestedResponse]:
        """
        Aggregates the ontology objects present in the `ObjectSet` from the provided object set definition, using a
        tree of named metrics and sub-aggregations.

        Metrics at the root of the aggregation are computed over the entire object set. Each sub-aggregation divides
        the objects of its parent bucket into buckets, and computes its own metrics and nested sub-aggregations for
        each bucket. Sibling sub-aggregations are computed independently over the same parent bucket. Each
        sub-aggregation can order its buckets by key or by one of its own metrics. The response mirrors the structure
        of the request.

        If a sub-aggregation's `bucketBy` sets `includeNullValues`, objects with a null key are returned in the
        sub-aggregation's `nullValueBucket` rather than in `buckets`.

        By default, the request fails if any sub-aggregation cannot be computed accurately. If `accuracy` is
        `ALLOW_APPROXIMATE`, results may be approximate. Accuracy is reported per sub-aggregation:
        each sub-aggregation result reports its own `accuracy` and `excludedItems`, so callers can tell which
        sub-aggregations are approximate.


        Required scopes: [api:ontologies-read]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param aggregation:
        :type aggregation: NestedAggregation
        :param object_set:
        :type object_set: ObjectSet
        :param accuracy:
        :type accuracy: Optional[AggregationAccuracyRequest]
        :param branch: The Foundry branch to aggregate the objects from. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param include_compute_usage:
        :type include_compute_usage: Optional[IncludeComputeUsage]
        :param preview: A boolean flag that, when set to true, enables the use of beta features in preview mode.
        :type preview: Optional[PreviewMode]
        :param scenario_rid: The resource identifier of an ontology scenario to aggregate the objects on.
        :type scenario_rid: Optional[OntologyScenarioRid]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The package version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param trace_parent: The W3C trace parent header included in the request.
        :type trace_parent: Optional[TraceParent]
        :param trace_state: The W3C trace state header included in the request.
        :type trace_state: Optional[TraceState]
        :param transaction_id: The ID of an Ontology transaction to read from. Transactions are an experimental feature and all workflows may not be supported.
        :type transaction_id: Optional[OntologyTransactionId]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[ontologies_models.AggregateObjectSetNestedResponse]
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/objectSets/aggregateNested",
                query_params={
                    "branch": branch,
                    "preview": preview,
                    "scenarioRid": scenario_rid,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                    "transactionId": transaction_id,
                },
                path_params={
                    "ontology": ontology,
                },
                header_params={
                    "traceParent": trace_parent,
                    "traceState": trace_state,
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.AggregateObjectSetNestedRequest(
                    object_set=object_set,
                    aggregation=aggregation,
                    accuracy=accuracy,
                    include_compute_usage=include_compute_usage,
                ),
                response_type=ontologies_models.AggregateObjectSetNestedResponse,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def create_temporary(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        *,
        object_set: ontologies_models.ObjectSet,
        branch: typing.Optional[core_models.FoundryBranch] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        trace_parent: typing.Optional[core_models.TraceParent] = None,
        trace_state: typing.Optional[core_models.TraceState] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[ontologies_models.CreateTemporaryObjectSetResponseV2]:
        """
        Creates a temporary `ObjectSet` from the given definition. This `ObjectSet` expires after one hour.


        Required scopes: [api:ontologies-read, api:ontologies-write]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param object_set:
        :type object_set: ObjectSet
        :param branch: The Foundry branch to reference. If not specified, the default branch will be used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param preview: A boolean flag that, when set to true, enables the use of beta features in preview mode.
        :type preview: Optional[PreviewMode]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The package version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param trace_parent: The W3C trace parent header included in the request.
        :type trace_parent: Optional[TraceParent]
        :param trace_state: The W3C trace state header included in the request.
        :type trace_state: Optional[TraceState]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[ontologies_models.CreateTemporaryObjectSetResponseV2]
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/objectSets/createTemporary",
                query_params={
                    "branch": branch,
                    "preview": preview,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                },
                path_params={
                    "ontology": ontology,
                },
                header_params={
                    "traceParent": trace_parent,
                    "traceState": trace_state,
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.CreateTemporaryObjectSetRequestV2(
                    object_set=object_set,
                ),
                response_type=ontologies_models.CreateTemporaryObjectSetResponseV2,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def get(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        object_set_rid: ontologies_models.ObjectSetRid,
        *,
        preview: typing.Optional[core_models.PreviewMode] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[ontologies_models.ObjectSet]:
        """
        Gets the definition of the `ObjectSet` with the given RID.


        Required scopes: []

        :param ontology:
        :type ontology: OntologyIdentifier
        :param object_set_rid: The RID of the object set.
        :type object_set_rid: ObjectSetRid
        :param preview: A boolean flag that, when set to true, enables the use of beta features in preview mode.
        :type preview: Optional[PreviewMode]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[ontologies_models.ObjectSet]
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="GET",
                resource_path="/v2/ontologies/{ontology}/objectSets/{objectSetRid}",
                query_params={
                    "preview": preview,
                },
                path_params={
                    "ontology": ontology,
                    "objectSetRid": object_set_rid,
                },
                header_params={
                    "Accept": "application/json",
                },
                body=None,
                response_type=ontologies_models.ObjectSet,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def load(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        *,
        object_set: ontologies_models.ObjectSet,
        select: typing.List[ontologies_models.SelectedPropertyApiName],
        branch: typing.Optional[core_models.FoundryBranch] = None,
        default_load_level: typing.Optional[ontologies_models.PropertyLoadLevel] = None,
        exclude_rid: typing.Optional[bool] = None,
        execute_in_memory_only: typing.Optional[bool] = None,
        include_compute_usage: typing.Optional[core_models.IncludeComputeUsage] = None,
        load_ontology_defined_derived_properties: typing.Optional[bool] = None,
        load_property_securities: typing.Optional[bool] = None,
        order_by: typing.Optional[ontologies_models.SearchOrderByV2] = None,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        reference_signing_options: typing.Optional[
            ontologies_models.ReferenceSigningOptions
        ] = None,
        scenario_rid: typing.Optional[ontologies_models.OntologyScenarioRid] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        select_v2: typing.Optional[typing.List[ontologies_models.PropertyIdentifier]] = None,
        snapshot: typing.Optional[bool] = None,
        trace_parent: typing.Optional[core_models.TraceParent] = None,
        trace_state: typing.Optional[core_models.TraceState] = None,
        transaction_id: typing.Optional[ontologies_models.OntologyTransactionId] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[ontologies_models.LoadObjectSetResponseV2]:
        """
        Load the ontology objects present in the `ObjectSet` from the provided object set definition.

        For Object Storage V1 backed objects, this endpoint returns a maximum of 10,000 objects. After 10,000 objects have been returned and if more objects
        are available, attempting to load another page will result in an `ObjectsExceededLimit` error being returned. There is no limit on Object Storage V2 backed objects.

        Note that null value properties will not be returned.

        Vector properties will not be returned unless included in the `select` parameter.

        The `pageSize` parameter is a maximum. A page may contain fewer objects than requested if the
        objects in the page are large enough to reach an internal memory limit; this does not indicate
        that there are no more results. As long as the response contains a `nextPageToken`, the remaining
        objects can be retrieved by requesting subsequent pages.


        Required scopes: [api:ontologies-read]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param object_set:
        :type object_set: ObjectSet
        :param select:
        :type select: List[SelectedPropertyApiName]
        :param branch: The Foundry branch to load the object set from. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param default_load_level:
        :type default_load_level: Optional[PropertyLoadLevel]
        :param exclude_rid: A flag to exclude the retrieval of the `__rid` property. Setting this to true may improve performance of this endpoint for object types in OSV2.
        :type exclude_rid: Optional[bool]
        :param execute_in_memory_only: If true, the request fails with an error when it cannot be computed in-memory. Use this to opt into fast failure on requests that would otherwise require heavier computation.  Defaults to false.
        :type execute_in_memory_only: Optional[bool]
        :param include_compute_usage:
        :type include_compute_usage: Optional[IncludeComputeUsage]
        :param load_ontology_defined_derived_properties: A flag to load ontology-defined derived properties (OTDPs) in the response. Defaults to false. Only applies when no explicit property selection (`select`/`selectV2`) is provided; when specific properties are selected, this flag has no effect and the selected properties are always returned.  This feature is experimental and not yet generally available.
        :type load_ontology_defined_derived_properties: Optional[bool]
        :param load_property_securities: A flag to load the securities for all properties. Setting this flag to true will return a list of securities in the `propertySecurities` field of the response. Returned objects will return all properties as Secured Property Values, which provide the property data as well an index into the `propertySecurities` list. This feature is experimental and not yet generally available.
        :type load_property_securities: Optional[bool]
        :param order_by:
        :type order_by: Optional[SearchOrderByV2]
        :param page_size:
        :type page_size: Optional[PageSize]
        :param page_token:
        :type page_token: Optional[PageToken]
        :param reference_signing_options:
        :type reference_signing_options: Optional[ReferenceSigningOptions]
        :param scenario_rid: The resource identifier of an ontology scenario to load the object set from.
        :type scenario_rid: Optional[OntologyScenarioRid]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The package version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param select_v2: The identifiers of the properties to include in the response. Only selectV2 or select should be populated, but not both.
        :type select_v2: Optional[List[PropertyIdentifier]]
        :param snapshot: A flag to use snapshot consistency when paging. Setting this to true will give you a consistent view from before you start paging through the results, ensuring you do not get duplicate or missing items. Setting this to false will let new results enter as you page, but you may encounter duplicate or missing items. This defaults to false if not specified, which means you will always get the latest results.
        :type snapshot: Optional[bool]
        :param trace_parent: The W3C trace parent header included in the request.
        :type trace_parent: Optional[TraceParent]
        :param trace_state: The W3C trace state header included in the request.
        :type trace_state: Optional[TraceState]
        :param transaction_id: The ID of an Ontology transaction to read from. Transactions are an experimental feature and all workflows may not be supported.
        :type transaction_id: Optional[OntologyTransactionId]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[ontologies_models.LoadObjectSetResponseV2]
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/objectSets/loadObjects",
                query_params={
                    "branch": branch,
                    "executeInMemoryOnly": execute_in_memory_only,
                    "scenarioRid": scenario_rid,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                    "transactionId": transaction_id,
                },
                path_params={
                    "ontology": ontology,
                },
                header_params={
                    "traceParent": trace_parent,
                    "traceState": trace_state,
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.LoadObjectSetRequestV2(
                    object_set=object_set,
                    order_by=order_by,
                    select=select,
                    select_v2=select_v2,
                    default_load_level=default_load_level,
                    load_ontology_defined_derived_properties=load_ontology_defined_derived_properties,
                    page_token=page_token,
                    page_size=page_size,
                    exclude_rid=exclude_rid,
                    load_property_securities=load_property_securities,
                    snapshot=snapshot,
                    include_compute_usage=include_compute_usage,
                    reference_signing_options=reference_signing_options,
                ),
                response_type=ontologies_models.LoadObjectSetResponseV2,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def load_links(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        *,
        links: typing.List[ontologies_models.LinkTypeApiName],
        object_set: ontologies_models.ObjectSet,
        branch: typing.Optional[core_models.FoundryBranch] = None,
        execute_in_memory_only: typing.Optional[bool] = None,
        include_compute_usage: typing.Optional[core_models.IncludeComputeUsage] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        trace_parent: typing.Optional[core_models.TraceParent] = None,
        trace_state: typing.Optional[core_models.TraceState] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[ontologies_models.LoadObjectSetLinksResponseV2]:
        """
        Loads the specified links from the defined object set.

        Links are defined as a link type API name and object locators for the source and target objects
        where only the `__primaryKey` and `__apiName` properties are loaded.

        Links are grouped by source object locator; however, the links for a given source object may be
        split over multiple entries with the same source object locator.

        Please keep these limitations in mind:
        - Links returned may be stale. For example, primary keys returned by this endpoint may not exist anymore.
        - This endpoint requests links for 1,000 objects at a time. If, for any page of 1,000 objects, there are more
          than 100,000 links present, results are limited to 100,000 links and should be considered partial.
        - This endpoint does not support OSv1 links and will return an error if links provided are backed by OSv1.
        - This endpoint currently does not support interface object sets or interface links, but support will be added in the near future.


        Required scopes: [api:ontologies-read]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param links:
        :type links: List[LinkTypeApiName]
        :param object_set:
        :type object_set: ObjectSet
        :param branch: The Foundry branch to aggregate the objects from. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param execute_in_memory_only: If true, the request fails with an error when it cannot be computed in-memory. Use this to opt into fast failure on requests that would otherwise require heavier computation.  Defaults to false.
        :type execute_in_memory_only: Optional[bool]
        :param include_compute_usage:
        :type include_compute_usage: Optional[IncludeComputeUsage]
        :param page_token:
        :type page_token: Optional[PageToken]
        :param preview: A boolean flag that, when set to true, enables the use of beta features in preview mode.
        :type preview: Optional[PreviewMode]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The package version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param trace_parent: The W3C trace parent header included in the request.
        :type trace_parent: Optional[TraceParent]
        :param trace_state: The W3C trace state header included in the request.
        :type trace_state: Optional[TraceState]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[ontologies_models.LoadObjectSetLinksResponseV2]
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/objectSets/loadLinks",
                query_params={
                    "branch": branch,
                    "executeInMemoryOnly": execute_in_memory_only,
                    "preview": preview,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                },
                path_params={
                    "ontology": ontology,
                },
                header_params={
                    "traceParent": trace_parent,
                    "traceState": trace_state,
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.LoadObjectSetLinksRequestV2(
                    object_set=object_set,
                    links=links,
                    page_token=page_token,
                    include_compute_usage=include_compute_usage,
                ),
                response_type=ontologies_models.LoadObjectSetLinksResponseV2,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def load_multiple_object_types(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        *,
        object_set: ontologies_models.ObjectSet,
        select: typing.List[ontologies_models.SelectedPropertyApiName],
        branch: typing.Optional[core_models.FoundryBranch] = None,
        default_load_level: typing.Optional[ontologies_models.PropertyLoadLevel] = None,
        exclude_rid: typing.Optional[bool] = None,
        execute_in_memory_only: typing.Optional[bool] = None,
        include_compute_usage: typing.Optional[core_models.IncludeComputeUsage] = None,
        load_ontology_defined_derived_properties: typing.Optional[bool] = None,
        load_property_securities: typing.Optional[bool] = None,
        order_by: typing.Optional[ontologies_models.SearchOrderByV2] = None,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        reference_signing_options: typing.Optional[
            ontologies_models.ReferenceSigningOptions
        ] = None,
        scenario_rid: typing.Optional[ontologies_models.OntologyScenarioRid] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        select_v2: typing.Optional[typing.List[ontologies_models.PropertyIdentifier]] = None,
        snapshot: typing.Optional[bool] = None,
        trace_parent: typing.Optional[core_models.TraceParent] = None,
        trace_state: typing.Optional[core_models.TraceState] = None,
        transaction_id: typing.Optional[ontologies_models.OntologyTransactionId] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[ontologies_models.LoadObjectSetV2MultipleObjectTypesResponse]:
        """
        Load the ontology objects present in the `ObjectSet` from the provided object set definition. The resulting
        objects may be scoped to an object type, in which all the selected properties on the object type are returned, or scoped
        to an interface, in which only the object type properties that implement the properties of any interfaces in its
        scope are returned. For objects that are scoped to an interface in the result, a mapping from interface to
        object implementation is returned in order to interpret the objects as the interfaces that they implement.

        For Object Storage V1 backed objects, this endpoint returns a maximum of 10,000 objects. After 10,000 objects have been returned and if more objects
        are available, attempting to load another page will result in an `ObjectsExceededLimit` error being returned. There is no limit on Object Storage V2 backed objects.

        Note that null value properties will not be returned. In addition, property metadata (rid, apiName, and primaryKey)
        will be prefixed with '$' instead of '__' as is the case in `loadObjects`.

        Vector properties will not be returned unless included in the `select` parameter.

        The `pageSize` parameter is a maximum. A page may contain fewer objects than requested if the
        objects in the page are large enough to reach an internal memory limit; this does not indicate
        that there are no more results. As long as the response contains a `nextPageToken`, the remaining
        objects can be retrieved by requesting subsequent pages.


        Required scopes: [api:ontologies-read]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param object_set:
        :type object_set: ObjectSet
        :param select:
        :type select: List[SelectedPropertyApiName]
        :param branch: The Foundry branch to load the object set for multiple object types. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param default_load_level:
        :type default_load_level: Optional[PropertyLoadLevel]
        :param exclude_rid: A flag to exclude the retrieval of the `$rid` property. Setting this to true may improve performance of this endpoint for object types in OSV2.
        :type exclude_rid: Optional[bool]
        :param execute_in_memory_only: If true, the request fails with an error when it cannot be computed in-memory. Use this to opt into fast failure on requests that would otherwise require heavier computation.  Defaults to false.
        :type execute_in_memory_only: Optional[bool]
        :param include_compute_usage:
        :type include_compute_usage: Optional[IncludeComputeUsage]
        :param load_ontology_defined_derived_properties: A flag to load ontology-defined derived properties (OTDPs) in the response. Defaults to false. Only applies when no explicit property selection (`select`/`selectV2`) is provided; when specific properties are selected, this flag has no effect and the selected properties are always returned.  This flag does not affect interface properties that are implemented by an OTDP on an object type; those are always returned regardless of this flag.  This feature is experimental and not yet generally available.
        :type load_ontology_defined_derived_properties: Optional[bool]
        :param load_property_securities: A flag to load the securities for all properties. Setting this flag to true will return a list of securities in the `propertySecurities` field of the response. Returned objects will return all properties as Secured Property Values, which provide the property data as well an index into the `propertySecurities` list. This feature is experimental and not yet generally available.
        :type load_property_securities: Optional[bool]
        :param order_by:
        :type order_by: Optional[SearchOrderByV2]
        :param page_size:
        :type page_size: Optional[PageSize]
        :param page_token:
        :type page_token: Optional[PageToken]
        :param preview: A boolean flag that, when set to true, enables the use of beta features in preview mode.
        :type preview: Optional[PreviewMode]
        :param reference_signing_options:
        :type reference_signing_options: Optional[ReferenceSigningOptions]
        :param scenario_rid: The resource identifier of an ontology scenario to load the object set from.
        :type scenario_rid: Optional[OntologyScenarioRid]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The package version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param select_v2: The identifiers of the properties to include in the response. Only selectV2 or select should be populated, but not both.
        :type select_v2: Optional[List[PropertyIdentifier]]
        :param snapshot: A flag to use snapshot consistency when paging. Setting this to true will give you a consistent view from before you start paging through the results, ensuring you do not get duplicate or missing items. Setting this to false will let new results enter as you page, but you may encounter duplicate or missing items. This defaults to false if not specified, which means you will always get the latest results.
        :type snapshot: Optional[bool]
        :param trace_parent: The W3C trace parent header included in the request.
        :type trace_parent: Optional[TraceParent]
        :param trace_state: The W3C trace state header included in the request.
        :type trace_state: Optional[TraceState]
        :param transaction_id: The ID of an Ontology transaction to read from. Transactions are an experimental feature and all workflows may not be supported.
        :type transaction_id: Optional[OntologyTransactionId]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[ontologies_models.LoadObjectSetV2MultipleObjectTypesResponse]
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/objectSets/loadObjectsMultipleObjectTypes",
                query_params={
                    "branch": branch,
                    "executeInMemoryOnly": execute_in_memory_only,
                    "preview": preview,
                    "scenarioRid": scenario_rid,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                    "transactionId": transaction_id,
                },
                path_params={
                    "ontology": ontology,
                },
                header_params={
                    "traceParent": trace_parent,
                    "traceState": trace_state,
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.LoadObjectSetV2MultipleObjectTypesRequest(
                    object_set=object_set,
                    order_by=order_by,
                    select=select,
                    select_v2=select_v2,
                    default_load_level=default_load_level,
                    load_ontology_defined_derived_properties=load_ontology_defined_derived_properties,
                    page_token=page_token,
                    page_size=page_size,
                    exclude_rid=exclude_rid,
                    load_property_securities=load_property_securities,
                    snapshot=snapshot,
                    include_compute_usage=include_compute_usage,
                    reference_signing_options=reference_signing_options,
                ),
                response_type=ontologies_models.LoadObjectSetV2MultipleObjectTypesResponse,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )

    @core.maybe_ignore_preview
    @pydantic.validate_call
    @errors.handle_unexpected
    def load_objects_or_interfaces(
        self,
        ontology: ontologies_models.OntologyIdentifier,
        *,
        object_set: ontologies_models.ObjectSet,
        select: typing.List[ontologies_models.SelectedPropertyApiName],
        branch: typing.Optional[core_models.FoundryBranch] = None,
        default_load_level: typing.Optional[ontologies_models.PropertyLoadLevel] = None,
        exclude_rid: typing.Optional[bool] = None,
        execute_in_memory_only: typing.Optional[bool] = None,
        load_ontology_defined_derived_properties: typing.Optional[bool] = None,
        order_by: typing.Optional[ontologies_models.SearchOrderByV2] = None,
        page_size: typing.Optional[core_models.PageSize] = None,
        page_token: typing.Optional[core_models.PageToken] = None,
        preview: typing.Optional[core_models.PreviewMode] = None,
        reference_signing_options: typing.Optional[
            ontologies_models.ReferenceSigningOptions
        ] = None,
        scenario_rid: typing.Optional[ontologies_models.OntologyScenarioRid] = None,
        sdk_package_rid: typing.Optional[ontologies_models.SdkPackageRid] = None,
        sdk_version: typing.Optional[ontologies_models.SdkVersion] = None,
        select_v2: typing.Optional[typing.List[ontologies_models.PropertyIdentifier]] = None,
        snapshot: typing.Optional[bool] = None,
        trace_parent: typing.Optional[core_models.TraceParent] = None,
        trace_state: typing.Optional[core_models.TraceState] = None,
        transaction_id: typing.Optional[ontologies_models.OntologyTransactionId] = None,
        request_timeout: typing.Optional[core.Timeout] = None,
        _sdk_internal: core.SdkInternal = {},
    ) -> typing.Awaitable[ontologies_models.LoadObjectSetV2ObjectsOrInterfacesResponse]:
        """
        Load the ontology objects present in the `ObjectSet` from the provided object set definition. If the requested
        object set contains interfaces and the object can be viewed as an interface, it will contain the properties
        defined by the interface. If not, it will contain the properties defined by its object type. This allows directly
        loading all objects of an interface where all objects are viewed as the interface, for example.

        Note that the result object set cannot contain a mix of objects with "interface" properties and "object type"
        properties. Attempting to load an object set like this will result in an error.

        If an object in the result can be viewed as more than one interface, the request fails with an
        `UnsupportedObjectSet` error. For example, this happens when the object set intersects two interfaces that the
        object implements, or intersects an interface with a saved object set defined over a different interface. To
        load these objects, use `loadObjectsMultipleObjectTypes` instead. It returns each object with its object type
        properties, along with a mapping from each interface's properties to the object type's properties.

        For Object Storage V1 backed objects, this endpoint returns a maximum of 10,000 objects. After 10,000 objects have been returned and if more objects
        are available, attempting to load another page will result in an `ObjectsExceededLimit` error being returned. There is no limit on Object Storage V2 backed objects.

        Note that null value properties will not be returned. In addition, property metadata (rid, apiName, and primaryKey)
        will be prefixed with '$' instead of '__' as is the case in `/loadObjects`.

        Vector properties will not be returned unless included in the `select` parameter.

        The `pageSize` parameter is a maximum. A page may contain fewer objects than requested if the
        objects in the page are large enough to reach an internal memory limit; this does not indicate
        that there are no more results. As long as the response contains a `nextPageToken`, the remaining
        objects can be retrieved by requesting subsequent pages.


        Required scopes: [api:ontologies-read]

        :param ontology:
        :type ontology: OntologyIdentifier
        :param object_set:
        :type object_set: ObjectSet
        :param select:
        :type select: List[SelectedPropertyApiName]
        :param branch: The Foundry branch to load the objects or interfaces from. If not specified, the default branch is used. Branches are an experimental feature and not all workflows are supported.
        :type branch: Optional[FoundryBranch]
        :param default_load_level:
        :type default_load_level: Optional[PropertyLoadLevel]
        :param exclude_rid: A flag to exclude the retrieval of the `$rid` property. Setting this to true may improve performance of this endpoint for object types in OSV2.
        :type exclude_rid: Optional[bool]
        :param execute_in_memory_only: If true, the request fails with an error when it cannot be computed in-memory. Use this to opt into fast failure on requests that would otherwise require heavier computation.  Defaults to false.
        :type execute_in_memory_only: Optional[bool]
        :param load_ontology_defined_derived_properties: A flag to load ontology-defined derived properties (OTDPs) in the response. Defaults to false. Only applies when no explicit property selection (`select`/`selectV2`) is provided; when specific properties are selected, this flag has no effect and the selected properties are always returned.  This flag does not affect interface properties that are implemented by an OTDP on an object type; those are always returned regardless of this flag.  This feature is experimental and not yet generally available.
        :type load_ontology_defined_derived_properties: Optional[bool]
        :param order_by:
        :type order_by: Optional[SearchOrderByV2]
        :param page_size:
        :type page_size: Optional[PageSize]
        :param page_token:
        :type page_token: Optional[PageToken]
        :param preview: A boolean flag that, when set to true, enables the use of beta features in preview mode.
        :type preview: Optional[PreviewMode]
        :param reference_signing_options:
        :type reference_signing_options: Optional[ReferenceSigningOptions]
        :param scenario_rid: The resource identifier of an ontology scenario to load the objects or interfaces from.
        :type scenario_rid: Optional[OntologyScenarioRid]
        :param sdk_package_rid: The package rid of the generated SDK.
        :type sdk_package_rid: Optional[SdkPackageRid]
        :param sdk_version: The package version of the generated SDK.
        :type sdk_version: Optional[SdkVersion]
        :param select_v2: The identifiers of the properties to include in the response. Only selectV2 or select should be populated, but not both.
        :type select_v2: Optional[List[PropertyIdentifier]]
        :param snapshot: A flag to use snapshot consistency when paging. Setting this to true will give you a consistent view from before you start paging through the results, ensuring you do not get duplicate or missing items. Setting this to false will let new results enter as you page, but you may encounter duplicate or missing items. This defaults to false if not specified, which means you will always get the latest results.
        :type snapshot: Optional[bool]
        :param trace_parent: The W3C trace parent header included in the request.
        :type trace_parent: Optional[TraceParent]
        :param trace_state: The W3C trace state header included in the request.
        :type trace_state: Optional[TraceState]
        :param transaction_id: The ID of an Ontology transaction to read from. Transactions are an experimental feature and all workflows may not be supported.
        :type transaction_id: Optional[OntologyTransactionId]
        :param request_timeout: timeout setting for this request in seconds.
        :type request_timeout: Optional[int]
        :return: Returns the result object.
        :rtype: typing.Awaitable[ontologies_models.LoadObjectSetV2ObjectsOrInterfacesResponse]
        """

        return self._api_client.call_api(
            core.RequestInfo(
                method="POST",
                resource_path="/v2/ontologies/{ontology}/objectSets/loadObjectsOrInterfaces",
                query_params={
                    "branch": branch,
                    "executeInMemoryOnly": execute_in_memory_only,
                    "preview": preview,
                    "scenarioRid": scenario_rid,
                    "sdkPackageRid": sdk_package_rid,
                    "sdkVersion": sdk_version,
                    "transactionId": transaction_id,
                },
                path_params={
                    "ontology": ontology,
                },
                header_params={
                    "traceParent": trace_parent,
                    "traceState": trace_state,
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                },
                body=ontologies_models.LoadObjectSetV2ObjectsOrInterfacesRequest(
                    object_set=object_set,
                    order_by=order_by,
                    select=select,
                    select_v2=select_v2,
                    default_load_level=default_load_level,
                    load_ontology_defined_derived_properties=load_ontology_defined_derived_properties,
                    page_token=page_token,
                    page_size=page_size,
                    exclude_rid=exclude_rid,
                    snapshot=snapshot,
                    reference_signing_options=reference_signing_options,
                ),
                response_type=ontologies_models.LoadObjectSetV2ObjectsOrInterfacesResponse,
                request_timeout=request_timeout,
                throwable_errors={},
                response_mode=_sdk_internal.get("response_mode"),
            ),
        )


class _AsyncOntologyObjectSetClientRaw:
    def __init__(self, client: AsyncOntologyObjectSetClient) -> None:
        def aggregate(_: ontologies_models.AggregateObjectsResponseV2): ...
        def aggregate_nested(_: ontologies_models.AggregateObjectSetNestedResponse): ...
        def create_temporary(_: ontologies_models.CreateTemporaryObjectSetResponseV2): ...
        def get(_: ontologies_models.ObjectSet): ...
        def load(_: ontologies_models.LoadObjectSetResponseV2): ...
        def load_links(_: ontologies_models.LoadObjectSetLinksResponseV2): ...
        def load_multiple_object_types(
            _: ontologies_models.LoadObjectSetV2MultipleObjectTypesResponse,
        ): ...
        def load_objects_or_interfaces(
            _: ontologies_models.LoadObjectSetV2ObjectsOrInterfacesResponse,
        ): ...

        self.aggregate = core.async_with_raw_response(aggregate, client.aggregate)
        self.aggregate_nested = core.async_with_raw_response(
            aggregate_nested, client.aggregate_nested
        )
        self.create_temporary = core.async_with_raw_response(
            create_temporary, client.create_temporary
        )
        self.get = core.async_with_raw_response(get, client.get)
        self.load = core.async_with_raw_response(load, client.load)
        self.load_links = core.async_with_raw_response(load_links, client.load_links)
        self.load_multiple_object_types = core.async_with_raw_response(
            load_multiple_object_types, client.load_multiple_object_types
        )
        self.load_objects_or_interfaces = core.async_with_raw_response(
            load_objects_or_interfaces, client.load_objects_or_interfaces
        )


class _AsyncOntologyObjectSetClientStreaming:
    def __init__(self, client: AsyncOntologyObjectSetClient) -> None:
        def aggregate(_: ontologies_models.AggregateObjectsResponseV2): ...
        def aggregate_nested(_: ontologies_models.AggregateObjectSetNestedResponse): ...
        def create_temporary(_: ontologies_models.CreateTemporaryObjectSetResponseV2): ...
        def get(_: ontologies_models.ObjectSet): ...
        def load(_: ontologies_models.LoadObjectSetResponseV2): ...
        def load_links(_: ontologies_models.LoadObjectSetLinksResponseV2): ...
        def load_multiple_object_types(
            _: ontologies_models.LoadObjectSetV2MultipleObjectTypesResponse,
        ): ...
        def load_objects_or_interfaces(
            _: ontologies_models.LoadObjectSetV2ObjectsOrInterfacesResponse,
        ): ...

        self.aggregate = core.async_with_streaming_response(aggregate, client.aggregate)
        self.aggregate_nested = core.async_with_streaming_response(
            aggregate_nested, client.aggregate_nested
        )
        self.create_temporary = core.async_with_streaming_response(
            create_temporary, client.create_temporary
        )
        self.get = core.async_with_streaming_response(get, client.get)
        self.load = core.async_with_streaming_response(load, client.load)
        self.load_links = core.async_with_streaming_response(load_links, client.load_links)
        self.load_multiple_object_types = core.async_with_streaming_response(
            load_multiple_object_types, client.load_multiple_object_types
        )
        self.load_objects_or_interfaces = core.async_with_streaming_response(
            load_objects_or_interfaces, client.load_objects_or_interfaces
        )
