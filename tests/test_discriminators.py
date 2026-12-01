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


import pydantic
import pytest

from foundry_sdk.v1.core import models as models_core_v1
from foundry_sdk.v1.datasets import models as models_datasets_v1
from foundry_sdk.v1.geo import models as models_geo_v1
from foundry_sdk.v1.ontologies import models as models_ontologies_v1
from foundry_sdk.v2.admin import models as models_admin_v2
from foundry_sdk.v2.agents import models as models_agents_v2
from foundry_sdk.v2.aip_agents import models as models_aip_agents_v2
from foundry_sdk.v2.audit import models as models_audit_v2
from foundry_sdk.v2.checkpoints import models as models_checkpoints_v2
from foundry_sdk.v2.comments import models as models_comments_v2
from foundry_sdk.v2.connectivity import models as models_connectivity_v2
from foundry_sdk.v2.core import models as models_core_v2
from foundry_sdk.v2.data_health import models as models_data_health_v2
from foundry_sdk.v2.datasets import models as models_datasets_v2
from foundry_sdk.v2.filesystem import models as models_filesystem_v2
from foundry_sdk.v2.functions import models as models_functions_v2
from foundry_sdk.v2.geo import models as models_geo_v2
from foundry_sdk.v2.language_models import models as models_language_models_v2
from foundry_sdk.v2.media_sets import models as models_media_sets_v2
from foundry_sdk.v2.models import models as models_models_v2
from foundry_sdk.v2.notepad import models as models_notepad_v2
from foundry_sdk.v2.observability import models as models_observability_v2
from foundry_sdk.v2.ontologies import models as models_ontologies_v2
from foundry_sdk.v2.orchestration import models as models_orchestration_v2
from foundry_sdk.v2.sql_queries import models as models_sql_queries_v2
from foundry_sdk.v2.streams import models as models_streams_v2
from foundry_sdk.v2.third_party_applications import (
    models as models_third_party_applications_v2,
)  # NOQA
from foundry_sdk.v2.widgets import models as models_widgets_v2
from foundry_sdk.v3.core import models as models_core_v3
from foundry_sdk.v3.endpoints import models as models_endpoints_v3
from foundry_sdk.v3.filesystem import models as models_filesystem_v3
from foundry_sdk.v3.marketplace import models as models_marketplace_v3
from foundry_sdk.v3.orchestrator import models as models_orchestrator_v3
from foundry_sdk.v3.tiles import models as models_tiles_v3


def test_can_validate_types():
    """
    The discriminators types are difficult to construct. This test ensures
    that all discriminators are importable without raising any issues.
    """

    for models, model_name in [
        *[(models_core_v1, model_name) for model_name in dir(models_core_v1)],
        *[(models_datasets_v1, model_name) for model_name in dir(models_datasets_v1)],
        *[(models_geo_v1, model_name) for model_name in dir(models_geo_v1)],
        *[(models_ontologies_v1, model_name) for model_name in dir(models_ontologies_v1)],
        *[(models_admin_v2, model_name) for model_name in dir(models_admin_v2)],
        *[(models_agents_v2, model_name) for model_name in dir(models_agents_v2)],
        *[(models_aip_agents_v2, model_name) for model_name in dir(models_aip_agents_v2)],
        *[(models_audit_v2, model_name) for model_name in dir(models_audit_v2)],
        *[(models_checkpoints_v2, model_name) for model_name in dir(models_checkpoints_v2)],
        *[(models_comments_v2, model_name) for model_name in dir(models_comments_v2)],
        *[(models_connectivity_v2, model_name) for model_name in dir(models_connectivity_v2)],
        *[(models_core_v2, model_name) for model_name in dir(models_core_v2)],
        *[(models_data_health_v2, model_name) for model_name in dir(models_data_health_v2)],
        *[(models_datasets_v2, model_name) for model_name in dir(models_datasets_v2)],
        *[(models_filesystem_v2, model_name) for model_name in dir(models_filesystem_v2)],
        *[(models_functions_v2, model_name) for model_name in dir(models_functions_v2)],
        *[(models_geo_v2, model_name) for model_name in dir(models_geo_v2)],
        *[(models_language_models_v2, model_name) for model_name in dir(models_language_models_v2)],
        *[(models_media_sets_v2, model_name) for model_name in dir(models_media_sets_v2)],
        *[(models_models_v2, model_name) for model_name in dir(models_models_v2)],
        *[(models_notepad_v2, model_name) for model_name in dir(models_notepad_v2)],
        *[(models_observability_v2, model_name) for model_name in dir(models_observability_v2)],
        *[(models_ontologies_v2, model_name) for model_name in dir(models_ontologies_v2)],
        *[(models_orchestration_v2, model_name) for model_name in dir(models_orchestration_v2)],
        *[(models_sql_queries_v2, model_name) for model_name in dir(models_sql_queries_v2)],
        *[(models_streams_v2, model_name) for model_name in dir(models_streams_v2)],
        *[
            (models_third_party_applications_v2, model_name)
            for model_name in dir(models_third_party_applications_v2)
        ],
        *[(models_widgets_v2, model_name) for model_name in dir(models_widgets_v2)],
        *[(models_core_v3, model_name) for model_name in dir(models_core_v3)],
        *[(models_endpoints_v3, model_name) for model_name in dir(models_endpoints_v3)],
        *[(models_filesystem_v3, model_name) for model_name in dir(models_filesystem_v3)],
        *[(models_marketplace_v3, model_name) for model_name in dir(models_marketplace_v3)],
        *[(models_orchestrator_v3, model_name) for model_name in dir(models_orchestrator_v3)],
        *[(models_tiles_v3, model_name) for model_name in dir(models_tiles_v3)],
    ]:
        klass = getattr(models, model_name)

        if "Annotated[Union[" not in str(klass):
            continue

        try:
            ta = pydantic.TypeAdapter(klass)
        except pydantic.PydanticUndefinedAnnotation as e:
            print(model_name, str(klass))
            raise e

        with pytest.raises(pydantic.ValidationError) as error:
            ta.validate_python({})

        assert error.value.errors(include_url=False) == [
            {
                "type": "union_tag_not_found",
                "loc": (),
                "msg": "Unable to extract tag using discriminator 'type'",
                "input": {},
                "ctx": {"discriminator": "'type'"},
            }
        ]
