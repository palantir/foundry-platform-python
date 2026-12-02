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


from __future__ import annotations

import typing

import pydantic
import typing_extensions

from foundry_sdk import _core as core


class AnyType(core.ModelBase):
    """AnyType"""

    type: typing.Literal["any"] = "any"


class AttachmentType(core.ModelBase):
    """AttachmentType"""

    type: typing.Literal["attachment"] = "attachment"


Attribution: typing_extensions.TypeAlias = str
"""Attribution for a request"""


class BinaryType(core.ModelBase):
    """Binary data represented as a base64-encoded string."""

    type: typing.Literal["binary"] = "binary"


class BooleanType(core.ModelBase):
    """BooleanType"""

    type: typing.Literal["boolean"] = "boolean"


class ByteType(core.ModelBase):
    """ByteType"""

    type: typing.Literal["byte"] = "byte"


class CipherTextType(core.ModelBase):
    """CipherTextType"""

    default_cipher_channel: typing.Optional[str] = pydantic.Field(alias=str("defaultCipherChannel"), default=None)  # type: ignore[literal-required]
    """An optional Cipher Channel RID which can be used for encryption updates to empty values."""

    type: typing.Literal["cipherText"] = "cipherText"


ContentLength: typing_extensions.TypeAlias = core.Long
"""ContentLength"""


ContentType: typing_extensions.TypeAlias = str
"""ContentType"""


class DateType(core.ModelBase):
    """DateType"""

    type: typing.Literal["date"] = "date"


class DecimalType(core.ModelBase):
    """DecimalType"""

    precision: typing.Optional[int] = None
    """The total number of digits of the Decimal type. The maximum value is 38."""

    scale: typing.Optional[int] = None
    """The number of digits to the right of the decimal point. The maximum value is 38."""

    type: typing.Literal["decimal"] = "decimal"


DisplayName: typing_extensions.TypeAlias = str
"""The display name of the entity."""


DistanceUnit: typing_extensions.TypeAlias = typing.Literal[
    "MILLIMETERS",
    "CENTIMETERS",
    "METERS",
    "KILOMETERS",
    "INCHES",
    "FEET",
    "YARDS",
    "MILES",
    "NAUTICAL_MILES",
]
"""DistanceUnit"""


class DoubleType(core.ModelBase):
    """DoubleType"""

    type: typing.Literal["double"] = "double"


FilePath: typing_extensions.TypeAlias = str
"""
The path to a File within Foundry. Paths are relative and must not start with a leading slash.
Examples: `my-file.txt`, `path/to/my-file.jpg`, `dataframe.snappy.parquet`.
"""


Filename: typing_extensions.TypeAlias = str
"""The name of a File within Foundry. Examples: `my-file.txt`, `my-file.jpg`, `dataframe.snappy.parquet`."""


class FloatType(core.ModelBase):
    """FloatType"""

    type: typing.Literal["float"] = "float"


FolderRid: typing_extensions.TypeAlias = core.RID
"""FolderRid"""


FoundryBranch: typing_extensions.TypeAlias = str
"""The global Foundry branch, specified as either its rid or its dataset branch identifier."""


class GeoShapeType(core.ModelBase):
    """GeoShapeType"""

    type: typing.Literal["geoshape"] = "geoshape"


class GeohashType(core.ModelBase):
    """GeohashType"""

    type: typing.Literal["geohash"] = "geohash"


class GroupType(core.ModelBase):
    """A group identifier represented as a string."""

    type: typing.Literal["group"] = "group"


class IntegerType(core.ModelBase):
    """IntegerType"""

    type: typing.Literal["integer"] = "integer"


class LongType(core.ModelBase):
    """LongType"""

    type: typing.Literal["long"] = "long"


class MarkingType(core.ModelBase):
    """MarkingType"""

    marking_type: typing.Optional[MarkingTypeValue] = pydantic.Field(alias=str("markingType"), default=None)  # type: ignore[literal-required]
    type: typing.Literal["marking"] = "marking"


MarkingTypeValue: typing_extensions.TypeAlias = typing.Literal["CBAC", "MANDATORY"]
"""
The kind of marking applied by a marking property type.
- `CBAC`: Classification-based access control markings.
- `MANDATORY`: Standard non-classification markings. Example - Organizations.
"""


class MediaReferenceType(core.ModelBase):
    """MediaReferenceType"""

    type: typing.Literal["mediaReference"] = "mediaReference"


MediaType: typing_extensions.TypeAlias = str
"""
The [media type](https://www.iana.org/assignments/media-types/media-types.xhtml) of the file or attachment.
Examples: `application/json`, `application/pdf`, `application/octet-stream`, `image/jpeg`
"""


class NullType(core.ModelBase):
    """NullType"""

    type: typing.Literal["null"] = "null"


OperationScope: typing_extensions.TypeAlias = str
"""OperationScope"""


PageSize: typing_extensions.TypeAlias = int
"""The page size to use for the endpoint."""


PageToken: typing_extensions.TypeAlias = str
"""
The page token indicates where to start paging. This should be omitted from the first page's request.
To fetch the next page, clients should take the value from the `nextPageToken` field of the previous response
and use it to populate the `pageToken` field of the next request.
"""


PreviewMode: typing_extensions.TypeAlias = bool
"""Enables the use of preview functionality."""


class PrincipalDataType(core.ModelBase):
    """
    A user or group represented as an object with `type` and `id` fields.
    The `type` is `user` or `group`, and `id` is the corresponding identifier string.
    For example, `{"type": "user", "id": "00000000-0000-0000-0000-000000000001"}`.
    """

    type: typing.Literal["principal"] = "principal"


ReleaseStatus: typing_extensions.TypeAlias = typing.Literal[
    "ACTIVE", "ENDORSED", "EXPERIMENTAL", "DEPRECATED"
]
"""The release status of the entity."""


class ShortType(core.ModelBase):
    """ShortType"""

    type: typing.Literal["short"] = "short"


SizeBytes: typing_extensions.TypeAlias = core.Long
"""The size of the file or attachment in bytes."""


class StringType(core.ModelBase):
    """StringType"""

    type: typing.Literal["string"] = "string"


StructFieldName: typing_extensions.TypeAlias = str
"""The name of a field in a `Struct`."""


class TimestampType(core.ModelBase):
    """TimestampType"""

    type: typing.Literal["timestamp"] = "timestamp"


TotalCount: typing_extensions.TypeAlias = core.Long
"""The total number of items across all pages."""


TraceParent: typing_extensions.TypeAlias = str
"""The W3C Trace Context `traceparent` header value used to propagate distributed tracing information for Foundry telemetry. See https://www.w3.org/TR/trace-context/#traceparent-header for more details. Note the 16 byte trace ID encoded in the header must be derived from a time based uuid to be used within Foundry."""


TraceState: typing_extensions.TypeAlias = str
"""The W3C Trace Context `tracestate` header value, which is used to propagate vendor specific distributed tracing information for Foundry telemetry. See https://www.w3.org/TR/trace-context/#tracestate-header for more details."""


class UnsupportedType(core.ModelBase):
    """UnsupportedType"""

    unsupported_type: str = pydantic.Field(alias=str("unsupportedType"))  # type: ignore[literal-required]
    params: typing.Dict[UnsupportedTypeParamKey, UnsupportedTypeParamValue]
    type: typing.Literal["unsupported"] = "unsupported"


UnsupportedTypeParamKey: typing_extensions.TypeAlias = str
"""UnsupportedTypeParamKey"""


UnsupportedTypeParamValue: typing_extensions.TypeAlias = str
"""UnsupportedTypeParamValue"""


class UserType(core.ModelBase):
    """A user identifier represented as a string."""

    type: typing.Literal["user"] = "user"


class VoidType(core.ModelBase):
    """VoidType"""

    type: typing.Literal["void"] = "void"


core.resolve_forward_references_in_module(__name__)

__all__ = [
    "AnyType",
    "AttachmentType",
    "Attribution",
    "BinaryType",
    "BooleanType",
    "ByteType",
    "CipherTextType",
    "ContentLength",
    "ContentType",
    "DateType",
    "DecimalType",
    "DisplayName",
    "DistanceUnit",
    "DoubleType",
    "FilePath",
    "Filename",
    "FloatType",
    "FolderRid",
    "FoundryBranch",
    "GeoShapeType",
    "GeohashType",
    "GroupType",
    "IntegerType",
    "LongType",
    "MarkingType",
    "MarkingTypeValue",
    "MediaReferenceType",
    "MediaType",
    "NullType",
    "OperationScope",
    "PageSize",
    "PageToken",
    "PreviewMode",
    "PrincipalDataType",
    "ReleaseStatus",
    "ShortType",
    "SizeBytes",
    "StringType",
    "StructFieldName",
    "TimestampType",
    "TotalCount",
    "TraceParent",
    "TraceState",
    "UnsupportedType",
    "UnsupportedTypeParamKey",
    "UnsupportedTypeParamValue",
    "UserType",
    "VoidType",
]
