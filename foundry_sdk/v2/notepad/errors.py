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
from foundry_sdk.v2.core import models as core_models
from foundry_sdk.v2.filesystem import models as filesystem_models
from foundry_sdk.v2.notepad import models as notepad_models


class BlockHeightAboveMaximumParameters(typing_extensions.TypedDict):
    """BlockHeight must be less than or equal to 10000.0"""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    value: float
    """The value that was provided."""

    maxInclusive: float
    """The maximum value allowed."""


@dataclass
class BlockHeightAboveMaximum(errors.BadRequestError):
    name: typing.Literal["BlockHeightAboveMaximum"]
    parameters: BlockHeightAboveMaximumParameters
    error_instance_id: str


class BlockHeightBelowMinimumParameters(typing_extensions.TypedDict):
    """BlockHeight must be greater than 10.0"""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    value: float
    """The value that was provided."""

    minExclusive: float
    """The minimum value allowed."""


@dataclass
class BlockHeightBelowMinimum(errors.BadRequestError):
    name: typing.Literal["BlockHeightBelowMinimum"]
    parameters: BlockHeightBelowMinimumParameters
    error_instance_id: str


class BlockWidthAboveMaximumParameters(typing_extensions.TypedDict):
    """BlockWidth must be less than or equal to 2000.0"""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    value: float
    """The value that was provided."""

    maxInclusive: float
    """The maximum value allowed."""


@dataclass
class BlockWidthAboveMaximum(errors.BadRequestError):
    name: typing.Literal["BlockWidthAboveMaximum"]
    parameters: BlockWidthAboveMaximumParameters
    error_instance_id: str


class BlockWidthBelowMinimumParameters(typing_extensions.TypedDict):
    """BlockWidth must be greater than 10.0"""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    value: float
    """The value that was provided."""

    minExclusive: float
    """The minimum value allowed."""


@dataclass
class BlockWidthBelowMinimum(errors.BadRequestError):
    name: typing.Literal["BlockWidthBelowMinimum"]
    parameters: BlockWidthBelowMinimumParameters
    error_instance_id: str


class ContentFilePermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not content the File."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    fileRid: notepad_models.FileRid


@dataclass
class ContentFilePermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ContentFilePermissionDenied"]
    parameters: ContentFilePermissionDeniedParameters
    error_instance_id: str


class CreateDocumentPermissionDeniedParameters(typing_extensions.TypedDict):
    """The user does not have permission to create a Document in the specified folder."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    parentFolderRid: filesystem_models.FolderRid


@dataclass
class CreateDocumentPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["CreateDocumentPermissionDenied"]
    parameters: CreateDocumentPermissionDeniedParameters
    error_instance_id: str


class CreateExportJobPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not create the ExportJob."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class CreateExportJobPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["CreateExportJobPermissionDenied"]
    parameters: CreateExportJobPermissionDeniedParameters
    error_instance_id: str


class CreateNotepadDocumentPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not create the Document."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class CreateNotepadDocumentPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["CreateNotepadDocumentPermissionDenied"]
    parameters: CreateNotepadDocumentPermissionDeniedParameters
    error_instance_id: str


class CreatePlaceholderNotSupportedParameters(typing_extensions.TypedDict):
    """Placeholder elements cannot be included in DocumentContent when creating a Document."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class CreatePlaceholderNotSupported(errors.BadRequestError):
    name: typing.Literal["CreatePlaceholderNotSupported"]
    parameters: CreatePlaceholderNotSupportedParameters
    error_instance_id: str


class DocumentNotFoundParameters(typing_extensions.TypedDict):
    """The requested document was not found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    documentRid: notepad_models.DocumentRid


@dataclass
class DocumentNotFound(errors.NotFoundError):
    name: typing.Literal["DocumentNotFound"]
    parameters: DocumentNotFoundParameters
    error_instance_id: str


class ExportDocumentPermissionDeniedParameters(typing_extensions.TypedDict):
    """The user does not have export permissions on this Document."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    documentRid: notepad_models.DocumentRid


@dataclass
class ExportDocumentPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ExportDocumentPermissionDenied"]
    parameters: ExportDocumentPermissionDeniedParameters
    error_instance_id: str


class ExportGenerationJobPermissionDeniedParameters(typing_extensions.TypedDict):
    """The user does not have export permissions on this GenerationJob."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    generationJobRid: notepad_models.GenerationJobRid


@dataclass
class ExportGenerationJobPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["ExportGenerationJobPermissionDenied"]
    parameters: ExportGenerationJobPermissionDeniedParameters
    error_instance_id: str


class ExportJobNotFoundParameters(typing_extensions.TypedDict):
    """The given ExportJob could not be found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    exportJobRid: notepad_models.ExportJobRid


@dataclass
class ExportJobNotFound(errors.NotFoundError):
    name: typing.Literal["ExportJobNotFound"]
    parameters: ExportJobNotFoundParameters
    error_instance_id: str


class FileNotFoundParameters(typing_extensions.TypedDict):
    """The requested file was not found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    fileRid: notepad_models.FileRid


@dataclass
class FileNotFound(errors.NotFoundError):
    name: typing.Literal["FileNotFound"]
    parameters: FileNotFoundParameters
    error_instance_id: str


class FontSizeAboveMaximumParameters(typing_extensions.TypedDict):
    """FontSize must be less than or equal to 204.0"""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    value: float
    """The value that was provided."""

    maxInclusive: float
    """The maximum value allowed."""


@dataclass
class FontSizeAboveMaximum(errors.BadRequestError):
    name: typing.Literal["FontSizeAboveMaximum"]
    parameters: FontSizeAboveMaximumParameters
    error_instance_id: str


class FontSizeBelowMinimumParameters(typing_extensions.TypedDict):
    """FontSize must be greater than 5.0"""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    value: float
    """The value that was provided."""

    minExclusive: float
    """The minimum value allowed."""


@dataclass
class FontSizeBelowMinimum(errors.BadRequestError):
    name: typing.Literal["FontSizeBelowMinimum"]
    parameters: FontSizeBelowMinimumParameters
    error_instance_id: str


class GenerateTemplatePermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not generate the Template."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    templateRid: notepad_models.TemplateRid


@dataclass
class GenerateTemplatePermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["GenerateTemplatePermissionDenied"]
    parameters: GenerateTemplatePermissionDeniedParameters
    error_instance_id: str


class GenerationJobNotFoundParameters(typing_extensions.TypedDict):
    """The given GenerationJob could not be found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    generationJobRid: notepad_models.GenerationJobRid
    templateRid: notepad_models.TemplateRid


@dataclass
class GenerationJobNotFound(errors.NotFoundError):
    name: typing.Literal["GenerationJobNotFound"]
    parameters: GenerationJobNotFoundParameters
    error_instance_id: str


class GenerationJobStatusFailedParameters(typing_extensions.TypedDict):
    """The operation cannot be completed because the generation job has failed status."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    generationJobRid: notepad_models.GenerationJobRid


@dataclass
class GenerationJobStatusFailed(errors.InternalServerError):
    name: typing.Literal["GenerationJobStatusFailed"]
    parameters: GenerationJobStatusFailedParameters
    error_instance_id: str


class GenerationJobStatusRunningParameters(typing_extensions.TypedDict):
    """The operation cannot be completed because the generation job has running status."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    generationJobRid: notepad_models.GenerationJobRid


@dataclass
class GenerationJobStatusRunning(errors.InternalServerError):
    name: typing.Literal["GenerationJobStatusRunning"]
    parameters: GenerationJobStatusRunningParameters
    error_instance_id: str


class GetNotepadDocumentPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not get the Document."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    documentRid: notepad_models.DocumentRid


@dataclass
class GetNotepadDocumentPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["GetNotepadDocumentPermissionDenied"]
    parameters: GetNotepadDocumentPermissionDeniedParameters
    error_instance_id: str


class InvalidColorParameters(typing_extensions.TypedDict):
    """The provided color is not valid. Only CSS colors are supported (e.g. "#RRGGBB", "rgb(255,0,0)", "red")."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    color: notepad_models.Color


@dataclass
class InvalidColor(errors.BadRequestError):
    name: typing.Literal["InvalidColor"]
    parameters: InvalidColorParameters
    error_instance_id: str


class InvalidExportJobUserLocaleParameters(typing_extensions.TypedDict):
    """The provided user locale is not valid."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    userLocale: core_models.Locale


@dataclass
class InvalidExportJobUserLocale(errors.BadRequestError):
    name: typing.Literal["InvalidExportJobUserLocale"]
    parameters: InvalidExportJobUserLocaleParameters
    error_instance_id: str


class InvalidGenerationJobTemplateParameterParameters(typing_extensions.TypedDict):
    """A template parameter value is invalid (for example, is of the wrong type)."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    templateParameterName: notepad_models.TemplateParameterName
    reason: str


@dataclass
class InvalidGenerationJobTemplateParameter(errors.BadRequestError):
    name: typing.Literal["InvalidGenerationJobTemplateParameter"]
    parameters: InvalidGenerationJobTemplateParameterParameters
    error_instance_id: str


class InvalidGenerationJobTemplateVersionParameters(typing_extensions.TypedDict):
    """The provided template version doesn't exist or the template has no published versions."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    templateVersion: typing_extensions.NotRequired[notepad_models.TemplateVersion]


@dataclass
class InvalidGenerationJobTemplateVersion(errors.BadRequestError):
    name: typing.Literal["InvalidGenerationJobTemplateVersion"]
    parameters: InvalidGenerationJobTemplateVersionParameters
    error_instance_id: str


class InvalidListItemCheckedParameters(typing_extensions.TypedDict):
    """
    The list item's `checked` property is invalid. It must be present for items in a CHECKED list and absent for
    items in other lists. See reason for details.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    checked: typing_extensions.NotRequired[bool]
    reason: str


@dataclass
class InvalidListItemChecked(errors.BadRequestError):
    name: typing.Literal["InvalidListItemChecked"]
    parameters: InvalidListItemCheckedParameters
    error_instance_id: str


class InvalidListItemNestLevelParameters(typing_extensions.TypedDict):
    """
    The list item's `nestLevel` is invalid. The first item must have nest level 0, and later items must be at most
    one level deeper than the previous item. See reason for details.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    nestLevel: int
    reason: str


@dataclass
class InvalidListItemNestLevel(errors.BadRequestError):
    name: typing.Literal["InvalidListItemNestLevel"]
    parameters: InvalidListItemNestLevelParameters
    error_instance_id: str


class InvalidListItemsParameters(typing_extensions.TypedDict):
    """
    The list's `items` field is invalid. For example, a list must contain at least one list item. See reason for
    details.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    reason: str


@dataclass
class InvalidListItems(errors.BadRequestError):
    name: typing.Literal["InvalidListItems"]
    parameters: InvalidListItemsParameters
    error_instance_id: str


class InvalidTimezoneParameters(typing_extensions.TypedDict):
    """The provided timezone is not valid."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    userTimezone: core_models.ZoneId


@dataclass
class InvalidTimezone(errors.BadRequestError):
    name: typing.Literal["InvalidTimezone"]
    parameters: InvalidTimezoneParameters
    error_instance_id: str


class InvalidUrlParameters(typing_extensions.TypedDict):
    """The provided URL is not valid."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    url: str


@dataclass
class InvalidUrl(errors.BadRequestError):
    name: typing.Literal["InvalidUrl"]
    parameters: InvalidUrlParameters
    error_instance_id: str


class MissingGenerationJobTemplateParametersParameters(typing_extensions.TypedDict):
    """One or more template parameters are missing."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    templateParameterNames: typing.List[notepad_models.TemplateParameterName]


@dataclass
class MissingGenerationJobTemplateParameters(errors.BadRequestError):
    name: typing.Literal["MissingGenerationJobTemplateParameters"]
    parameters: MissingGenerationJobTemplateParametersParameters
    error_instance_id: str


class MissingHyperlinkTextParameters(typing_extensions.TypedDict):
    """Hyperlinks require at least one character of text."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore


@dataclass
class MissingHyperlinkText(errors.BadRequestError):
    name: typing.Literal["MissingHyperlinkText"]
    parameters: MissingHyperlinkTextParameters
    error_instance_id: str


class NestLevelAboveMaximumParameters(typing_extensions.TypedDict):
    """NestLevel must be less than or equal to 16"""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    value: int
    """The value that was provided."""

    maxInclusive: int
    """The maximum value allowed."""


@dataclass
class NestLevelAboveMaximum(errors.BadRequestError):
    name: typing.Literal["NestLevelAboveMaximum"]
    parameters: NestLevelAboveMaximumParameters
    error_instance_id: str


class NestLevelBelowMinimumParameters(typing_extensions.TypedDict):
    """NestLevel must be greater than or equal to 0"""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    value: int
    """The value that was provided."""

    minInclusive: int
    """The minimum value allowed."""


@dataclass
class NestLevelBelowMinimum(errors.BadRequestError):
    name: typing.Literal["NestLevelBelowMinimum"]
    parameters: NestLevelBelowMinimumParameters
    error_instance_id: str


class ObjectNotFoundParameters(typing_extensions.TypedDict):
    """An object referenced in the document content could not be found, or the user does not have access to it."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    object: notepad_models.ObjectReference


@dataclass
class ObjectNotFound(errors.NotFoundError):
    name: typing.Literal["ObjectNotFound"]
    parameters: ObjectNotFoundParameters
    error_instance_id: str


class PropertyNotFoundParameters(typing_extensions.TypedDict):
    """
    A property referenced in the document content could not be found on the referenced object, or the user does
    not have access to it.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    object: notepad_models.ObjectReference
    property: notepad_models.PropertyReference


@dataclass
class PropertyNotFound(errors.NotFoundError):
    name: typing.Literal["PropertyNotFound"]
    parameters: PropertyNotFoundParameters
    error_instance_id: str


class SaveDocumentGenerationJobPermissionDeniedParameters(typing_extensions.TypedDict):
    """Could not saveDocument the GenerationJob."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    generationJobRid: notepad_models.GenerationJobRid
    templateRid: notepad_models.TemplateRid


@dataclass
class SaveDocumentGenerationJobPermissionDenied(errors.PermissionDeniedError):
    name: typing.Literal["SaveDocumentGenerationJobPermissionDenied"]
    parameters: SaveDocumentGenerationJobPermissionDeniedParameters
    error_instance_id: str


class SetElementIdNotSupportedParameters(typing_extensions.TypedDict):
    """
    Element IDs are generated by the server. Clients cannot generate element IDs when creating a Document or
    inserting content into an existing Document. When editing, clients can reference and update existing elements.
    """

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    elementId: notepad_models.ElementId


@dataclass
class SetElementIdNotSupported(errors.BadRequestError):
    name: typing.Literal["SetElementIdNotSupported"]
    parameters: SetElementIdNotSupportedParameters
    error_instance_id: str


class TemplateNotFoundParameters(typing_extensions.TypedDict):
    """The requested template was not found."""

    __pydantic_config__ = {"extra": "allow"}  # type: ignore

    templateRid: notepad_models.TemplateRid


@dataclass
class TemplateNotFound(errors.NotFoundError):
    name: typing.Literal["TemplateNotFound"]
    parameters: TemplateNotFoundParameters
    error_instance_id: str


__all__ = [
    "BlockHeightAboveMaximum",
    "BlockHeightBelowMinimum",
    "BlockWidthAboveMaximum",
    "BlockWidthBelowMinimum",
    "ContentFilePermissionDenied",
    "CreateDocumentPermissionDenied",
    "CreateExportJobPermissionDenied",
    "CreateNotepadDocumentPermissionDenied",
    "CreatePlaceholderNotSupported",
    "DocumentNotFound",
    "ExportDocumentPermissionDenied",
    "ExportGenerationJobPermissionDenied",
    "ExportJobNotFound",
    "FileNotFound",
    "FontSizeAboveMaximum",
    "FontSizeBelowMinimum",
    "GenerateTemplatePermissionDenied",
    "GenerationJobNotFound",
    "GenerationJobStatusFailed",
    "GenerationJobStatusRunning",
    "GetNotepadDocumentPermissionDenied",
    "InvalidColor",
    "InvalidExportJobUserLocale",
    "InvalidGenerationJobTemplateParameter",
    "InvalidGenerationJobTemplateVersion",
    "InvalidListItemChecked",
    "InvalidListItemNestLevel",
    "InvalidListItems",
    "InvalidTimezone",
    "InvalidUrl",
    "MissingGenerationJobTemplateParameters",
    "MissingHyperlinkText",
    "NestLevelAboveMaximum",
    "NestLevelBelowMinimum",
    "ObjectNotFound",
    "PropertyNotFound",
    "SaveDocumentGenerationJobPermissionDenied",
    "SetElementIdNotSupported",
    "TemplateNotFound",
]
