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
from datetime import date

import pydantic
import typing_extensions

from foundry_sdk import _core as core
from foundry_sdk.v2.core import models as core_models
from foundry_sdk.v2.filesystem import models as filesystem_models
from foundry_sdk.v2.ontologies import models as ontologies_models

Alignment: typing_extensions.TypeAlias = typing.Literal["LEFT", "CENTER", "RIGHT"]
"""Alignment"""


Block: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union[
        "ObjectCard",
        "ObjectPropertyMarkdown",
        "Placeholder",
        "TextBlock",
        "List",
        "ObjectPropertyMedia",
    ],
    pydantic.Field(discriminator="type"),
]
"""Block"""


BlockHeight: typing_extensions.TypeAlias = float
"""
The height of a resizable block in pixels. Must be greater than 10 and at most 10,000.

Validation rules:
 * must be greater than 10.0
 * must be less than or equal to 10000.0
"""


class BlockSize(core.ModelBase):
    """The size of a resizable block."""

    height: BlockHeight
    width: BlockWidth


BlockWidth: typing_extensions.TypeAlias = float
"""
The width of a resizable block in pixels. Must be greater than 10 and at most 2,000.

Validation rules:
 * must be greater than 10.0
 * must be less than or equal to 2000.0
"""


Color: typing_extensions.TypeAlias = str
"""
A color value, such as a hexadecimal color ("#RRGGBB"), an RGB color ("rgb(255,0,0)"), or a named color
("red").
"""


class CreateDocumentRequest(core.ModelBase):
    """CreateDocumentRequest"""

    parent_folder_rid: FolderRid = pydantic.Field(alias=str("parentFolderRid"))  # type: ignore[literal-required]
    """The parent folder to create the Document in."""

    document_name: typing.Optional[str] = pydantic.Field(alias=str("documentName"), default=None)  # type: ignore[literal-required]
    """The name of the Document. If not provided, a name will be generated."""

    content: typing.Optional[DocumentContent] = None
    """The content of the Document. If omitted, the Document is created empty."""


class CreateExportJobRequest(core.ModelBase):
    """CreateExportJobRequest"""

    export_job_source: ExportJobSource = pydantic.Field(alias=str("exportJobSource"))  # type: ignore[literal-required]
    export_job_target: ExportJobTarget = pydantic.Field(alias=str("exportJobTarget"))  # type: ignore[literal-required]


class Document(core.ModelBase):
    """Document"""

    rid: DocumentRid


class DocumentContent(core.ModelBase):
    """The main body content of a Document."""

    children: typing.List[Block]


DocumentRid: typing_extensions.TypeAlias = core.RID
"""The unique identifier for a Document"""


class ExportJob(core.ModelBase):
    """ExportJob"""

    rid: ExportJobRid
    status: ExportJobStatus


class ExportJobDocumentSource(core.ModelBase):
    """ExportJobDocumentSource"""

    document_rid: DocumentRid = pydantic.Field(alias=str("documentRid"))  # type: ignore[literal-required]
    """Used to export contents from a Document"""

    type: typing.Literal["documentSource"] = "documentSource"


class ExportJobFailed(core.ModelBase):
    """The export job failed"""

    error_message: str = pydantic.Field(alias=str("errorMessage"))  # type: ignore[literal-required]
    """The error message explaining why the export failed"""

    error_code: typing.Optional[str] = pydantic.Field(alias=str("errorCode"), default=None)  # type: ignore[literal-required]
    error_instance_id: typing.Optional[str] = pydantic.Field(alias=str("errorInstanceId"), default=None)  # type: ignore[literal-required]
    type: typing.Literal["failed"] = "failed"


class ExportJobGenerationJobSource(core.ModelBase):
    """ExportJobGenerationJobSource"""

    template_rid: TemplateRid = pydantic.Field(alias=str("templateRid"))  # type: ignore[literal-required]
    generation_job_rid: GenerationJobRid = pydantic.Field(alias=str("generationJobRid"))  # type: ignore[literal-required]
    """Used to export contents from a GenerationJob that has successfully completed"""

    type: typing.Literal["generationJobSource"] = "generationJobSource"


class ExportJobPdfTarget(core.ModelBase):
    """ExportJobPdfTarget"""

    user_locale: core_models.Locale = pydantic.Field(alias=str("userLocale"))  # type: ignore[literal-required]
    """The locale to use for formatting in the export."""

    user_timezone: core_models.ZoneId = pydantic.Field(alias=str("userTimezone"))  # type: ignore[literal-required]
    """
    The timezone to use for formatting dates and times in the export. Only IANA timezones are accepted (a two
    part timezone ID in the form of Area/Location, e.g. 'America/New_York').
    """

    type: typing.Literal["pdf"] = "pdf"


ExportJobRid: typing_extensions.TypeAlias = core.RID
"""The unique identifier for an ExportJob"""


class ExportJobRunning(core.ModelBase):
    """The export job is currently running"""

    type: typing.Literal["running"] = "running"


ExportJobSource: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union["ExportJobGenerationJobSource", "ExportJobDocumentSource"],
    pydantic.Field(discriminator="type"),
]
"""Defines the source of contents for an ExportJob"""


ExportJobStatus: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union["ExportJobRunning", "ExportJobFailed", "ExportJobSucceeded"],
    pydantic.Field(discriminator="type"),
]
"""The status of an export job"""


class ExportJobSucceeded(core.ModelBase):
    """The export job succeeded"""

    file_rid: FileRid = pydantic.Field(alias=str("fileRid"))  # type: ignore[literal-required]
    """The File containing the exported content"""

    type: typing.Literal["succeeded"] = "succeeded"


FileRid: typing_extensions.TypeAlias = core.RID
"""The unique identifier for a File"""


FolderRid: typing_extensions.TypeAlias = core.RID
"""The unique resource identifier (RID) of a Folder."""


FontSize: typing_extensions.TypeAlias = float
"""
The font size in pixels, which must be greater than 5 and less than or equal to 204.

Validation rules:
 * must be greater than 5.0
 * must be less than or equal to 204.0
"""


class GenerateTemplateRequest(core.ModelBase):
    """GenerateTemplateRequest"""

    template_version: typing.Optional[TemplateVersion] = pydantic.Field(alias=str("templateVersion"), default=None)  # type: ignore[literal-required]
    """The published version of the template to use. If not provided, the latest published version will be used."""

    template_parameters: typing.Dict[TemplateParameterName, TemplateParameterValue] = pydantic.Field(alias=str("templateParameters"))  # type: ignore[literal-required]
    """The parameters to apply to the template during generation."""


class GenerationJob(core.ModelBase):
    """GenerationJob"""

    rid: GenerationJobRid
    status: GenerationJobStatus


class GenerationJobFailed(core.ModelBase):
    """The generation job failed"""

    error_message: str = pydantic.Field(alias=str("errorMessage"))  # type: ignore[literal-required]
    """The error message explaining why template generation failed"""

    type: typing.Literal["failed"] = "failed"


GenerationJobRid: typing_extensions.TypeAlias = core.RID
"""The unique identifier for a GenerationJob"""


class GenerationJobRunning(core.ModelBase):
    """The generation job is currently running"""

    type: typing.Literal["running"] = "running"


GenerationJobStatus: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union["GenerationJobRunning", "GenerationJobFailed", "GenerationJobSucceeded"],
    pydantic.Field(discriminator="type"),
]
"""The status of a GenerationJob"""


class GenerationJobSucceeded(core.ModelBase):
    """The generation job succeeded"""

    type: typing.Literal["succeeded"] = "succeeded"


class GetDocumentResponse(core.ModelBase):
    """GetDocumentResponse"""

    document_rid: DocumentRid = pydantic.Field(alias=str("documentRid"))  # type: ignore[literal-required]
    content: DocumentContent


class Hyperlink(core.ModelBase):
    """A link to a URL, displayed as one or more runs of formatted text."""

    text: typing.List[TextInline]
    url: str
    type: typing.Literal["hyperlink"] = "hyperlink"


Inline: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union[
        "Hyperlink", "ResourceMention", "ObjectPropertyMention", "Placeholder", "TextInline"
    ],
    pydantic.Field(discriminator="type"),
]
"""Inline"""


class List(core.ModelBase):
    """A bulleted, numbered, or checked list."""

    list_type: ListType = pydantic.Field(alias=str("listType"))  # type: ignore[literal-required]
    items: typing.List[ListItem]
    """The list items. A list must contain at least one item."""

    type: typing.Literal["list"] = "list"


class ListItem(core.ModelBase):
    """ListItem"""

    nest_level: NestLevel = pydantic.Field(alias=str("nestLevel"))  # type: ignore[literal-required]
    """
    The first item in a list must have nest level 0, and each subsequent item can be at most one level deeper
    than the preceding item.
    """

    checked: typing.Optional[bool] = None
    """Required for items in a CHECKED list and must be omitted for other list types."""

    content: ListItemContent


ListItemContent: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union["ObjectCard", "Placeholder", "ListItemInlines", "ObjectPropertyMedia"],
    pydantic.Field(discriminator="type"),
]
"""
The contents of a list item, either a run of inline elements, a single object card, or a single object
property media.
"""


class ListItemInlines(core.ModelBase):
    """ListItemInlines"""

    inlines: typing.List[Inline]
    type: typing.Literal["inlines"] = "inlines"


ListType: typing_extensions.TypeAlias = typing.Literal["BULLETED", "NUMBERED", "CHECKED"]
"""ListType"""


NestLevel: typing_extensions.TypeAlias = int
"""
The indentation level of a list item, from 0 to 16 inclusive.

Validation rules:
 * must be greater than or equal to 0
 * must be less than or equal to 16
"""


class ObjectCard(core.ModelBase):
    """A block displaying an Ontology object and its properties."""

    object: ObjectReference
    properties: typing.List[PropertyReference]
    """The properties to display, in order. If empty, a collection of default properties is displayed."""

    type: typing.Literal["objectCard"] = "objectCard"


class ObjectPropertyMarkdown(core.ModelBase):
    """A block displaying an Ontology object's property as Markdown."""

    allow_editing: typing.Optional[bool] = pydantic.Field(alias=str("allowEditing"), default=None)  # type: ignore[literal-required]
    """Whether the widget can be opened in edit mode. Defaults to true."""

    object: ObjectReference
    property: PropertyReference
    type: typing.Literal["objectPropertyMarkdown"] = "objectPropertyMarkdown"


class ObjectPropertyMedia(core.ModelBase):
    """A block displaying media from an Ontology object's property."""

    export_config: typing.Optional[ObjectPropertyMediaExportConfig] = pydantic.Field(alias=str("exportConfig"), default=None)  # type: ignore[literal-required]
    object: ObjectReference
    property: PropertyReference
    size: typing.Optional[BlockSize] = None
    """Several image media types support resizing. For other media types, this field may be ignored or cleared."""

    type: typing.Literal["objectPropertyMedia"] = "objectPropertyMedia"


class ObjectPropertyMediaExportConfig(core.ModelBase):
    """Configuration for how an object property media block is rendered when the document is exported."""

    auto_expand_widget_height: typing.Optional[bool] = pydantic.Field(alias=str("autoExpandWidgetHeight"), default=None)  # type: ignore[literal-required]
    """Whether the widget height should expand to fit its content when exported. Defaults to false."""

    avoid_page_break_in_widget: typing.Optional[bool] = pydantic.Field(alias=str("avoidPageBreakInWidget"), default=None)  # type: ignore[literal-required]
    """
    Whether to avoid splitting the widget across page breaks when exported. Defaults to true. Note, this field
    does not apply to DOCX export.
    """


class ObjectPropertyMention(core.ModelBase):
    """An inline mention displaying an Ontology object's property."""

    custom_value_for_empty_property: typing.Optional[str] = pydantic.Field(alias=str("customValueForEmptyProperty"), default=None)  # type: ignore[literal-required]
    """The text to display in place of an empty property value."""

    disable_link: typing.Optional[bool] = pydantic.Field(alias=str("disableLink"), default=None)  # type: ignore[literal-required]
    """If true, disables the link to Object Explorer from the object property. Defaults to false."""

    formatting: typing.Optional[TextFormatting] = None
    hide_icon: typing.Optional[bool] = pydantic.Field(alias=str("hideIcon"), default=None)  # type: ignore[literal-required]
    """Whether to hide the object type icon. Defaults to false."""

    hide_popover: typing.Optional[bool] = pydantic.Field(alias=str("hidePopover"), default=None)  # type: ignore[literal-required]
    """Whether to hide the popover on hover. Defaults to true."""

    object: ObjectReference
    ontology_formatting: typing.Optional[ObjectPropertyMentionOntologyFormatting] = pydantic.Field(alias=str("ontologyFormatting"), default=None)  # type: ignore[literal-required]
    property: PropertyReference
    """The property to display from the object."""

    show_property_name: typing.Optional[bool] = pydantic.Field(alias=str("showPropertyName"), default=None)  # type: ignore[literal-required]
    """Whether to show the property name alongside the value. Defaults to false."""

    type: typing.Literal["objectPropertyMention"] = "objectPropertyMention"


ObjectPropertyMentionOntologyFormatting: typing_extensions.TypeAlias = typing.Literal[
    "DEFAULT", "ONTOLOGY_FORMATTING"
]
"""
* `DEFAULT`: Use default property value rendering.
* `ONTOLOGY_FORMATTING`: Applies conditional formatting as defined in the Ontology Manager.
"""


class ObjectRidSelector(core.ModelBase):
    """Identifies an Ontology object by its object RID."""

    object_rid: ontologies_models.ObjectRid = pydantic.Field(alias=str("objectRid"))  # type: ignore[literal-required]
    type: typing.Literal["objectRid"] = "objectRid"


class Placeholder(core.ModelBase):
    """A stand-in for an element that this API cannot represent or that could not be loaded."""

    element_type: str = pydantic.Field(alias=str("elementType"))  # type: ignore[literal-required]
    """
    The type of element this placeholder stands in for, such as "ObjectCard", or "Unknown" if the type
    cannot be determined.
    """

    reason: str
    """
    A human-readable explanation of why a placeholder was returned. The wording may change, so clients
    should not parse it.
    """

    type: typing.Literal["placeholder"] = "placeholder"


class PropertyApiNameSelector(core.ModelBase):
    """Identifies an Ontology property by its property API name."""

    api_name: ontologies_models.PropertyApiName = pydantic.Field(alias=str("apiName"))  # type: ignore[literal-required]
    type: typing.Literal["apiName"] = "apiName"


class ResourceMention(core.ModelBase):
    """An inline mention of a Foundry resource."""

    resource_rid: filesystem_models.ResourceRid = pydantic.Field(alias=str("resourceRid"))  # type: ignore[literal-required]
    """
    The RID of the Foundry resource to mention. The resource is not validated when the document is created;
    mentions of resources that don't exist or that the reader can't access are still stored.
    """

    formatting: typing.Optional[TextFormatting] = None
    """Text formatting for the mention. If omitted, the default formatting is used."""

    type: typing.Literal["resourceMention"] = "resourceMention"


class SaveDocumentGenerationJobRequest(core.ModelBase):
    """SaveDocumentGenerationJobRequest"""

    document_name: typing.Optional[str] = pydantic.Field(alias=str("documentName"), default=None)  # type: ignore[literal-required]
    """The name of the document to save. If not provided, a name will be generated."""

    parent_folder_rid: filesystem_models.FolderRid = pydantic.Field(alias=str("parentFolderRid"))  # type: ignore[literal-required]
    """The parent folder to save the document in."""


class SaveDocumentResponse(core.ModelBase):
    """Response for saving a document"""

    document_rid: DocumentRid = pydantic.Field(alias=str("documentRid"))  # type: ignore[literal-required]
    """The RID of the newly created document"""


class TemplateParameterDateTimeValue(core.ModelBase):
    """DateTime parameter value"""

    timestamp: core.Long
    """The number of milliseconds since Unix epoch (January 1, 1970 00:00:00 UTC)."""

    timezone: core_models.ZoneId
    """
    The timezone associated with the DateTime value. Only IANA timezones are accepted (a two part timezone ID
    in the form of Area/Location, e.g. 'America/New_York').
    """

    type: typing.Literal["dateTime"] = "dateTime"


class TemplateParameterDateValue(core.ModelBase):
    """Date parameter value"""

    value: date
    type: typing.Literal["date"] = "date"


class TemplateParameterDoubleValue(core.ModelBase):
    """Double parameter value"""

    value: float
    type: typing.Literal["double"] = "double"


TemplateParameterName: typing_extensions.TypeAlias = str
"""The name of a Template parameter"""


class TemplateParameterObjectRidValue(core.ModelBase):
    """Object RID parameter value"""

    value: ontologies_models.ObjectRid
    type: typing.Literal["objectRid"] = "objectRid"


class TemplateParameterObjectSetRidValue(core.ModelBase):
    """Object set RID parameter value"""

    value: ontologies_models.ObjectSetRid
    type: typing.Literal["objectSetRid"] = "objectSetRid"


class TemplateParameterStringValue(core.ModelBase):
    """String parameter value"""

    value: str
    type: typing.Literal["string"] = "string"


TemplateParameterValue: typing_extensions.TypeAlias = typing_extensions.Annotated[
    typing.Union[
        "TemplateParameterObjectSetRidValue",
        "TemplateParameterDateValue",
        "TemplateParameterDateTimeValue",
        "TemplateParameterStringValue",
        "TemplateParameterDoubleValue",
        "TemplateParameterObjectRidValue",
    ],
    pydantic.Field(discriminator="type"),
]
"""A value for a template parameter"""


TemplateRid: typing_extensions.TypeAlias = core.RID
"""The unique identifier for a Template"""


TemplateVersion: typing_extensions.TypeAlias = core.Long
"""The version number of a Template"""


class TextBlock(core.ModelBase):
    """TextBlock"""

    text_block_type: TextBlockType = pydantic.Field(alias=str("textBlockType"))  # type: ignore[literal-required]
    alignment: typing.Optional[Alignment] = None
    inlines: typing.List[Inline]
    type: typing.Literal["text"] = "text"


TextBlockType: typing_extensions.TypeAlias = typing.Literal[
    "PARAGRAPH",
    "HEADING_ONE",
    "HEADING_TWO",
    "HEADING_THREE",
    "BLOCKQUOTE",
    "CODE_BLOCK",
    "MUTED_TEXT",
]
"""TextBlockType"""


class TextFormatting(core.ModelBase):
    """TextFormatting"""

    bold: typing.Optional[bool] = None
    code: typing.Optional[bool] = None
    font_size: typing.Optional[FontSize] = pydantic.Field(alias=str("fontSize"), default=None)  # type: ignore[literal-required]
    highlight_color: typing.Optional[Color] = pydantic.Field(alias=str("highlightColor"), default=None)  # type: ignore[literal-required]
    italic: typing.Optional[bool] = None
    strikethrough: typing.Optional[bool] = None
    text_color: typing.Optional[Color] = pydantic.Field(alias=str("textColor"), default=None)  # type: ignore[literal-required]
    underline: typing.Optional[bool] = None
    vertical_positioning: typing.Optional[VerticalPositioning] = pydantic.Field(alias=str("verticalPositioning"), default=None)  # type: ignore[literal-required]


class TextInline(core.ModelBase):
    """A run of text with optional formatting applied to the entire run."""

    formatting: typing.Optional[TextFormatting] = None
    text: str
    type: typing.Literal["text"] = "text"


VerticalPositioning: typing_extensions.TypeAlias = typing.Literal["SUPERSCRIPT", "SUBSCRIPT"]
"""VerticalPositioning"""


ExportJobTarget: typing_extensions.TypeAlias = ExportJobPdfTarget
"""The target format that the job will export to."""


ObjectReference: typing_extensions.TypeAlias = ObjectRidSelector
"""A reference to an Ontology object."""


PropertyReference: typing_extensions.TypeAlias = PropertyApiNameSelector
"""A reference to an Ontology property."""


core.resolve_forward_references_in_module(__name__)

__all__ = [
    "Alignment",
    "Block",
    "BlockHeight",
    "BlockSize",
    "BlockWidth",
    "Color",
    "CreateDocumentRequest",
    "CreateExportJobRequest",
    "Document",
    "DocumentContent",
    "DocumentRid",
    "ExportJob",
    "ExportJobDocumentSource",
    "ExportJobFailed",
    "ExportJobGenerationJobSource",
    "ExportJobPdfTarget",
    "ExportJobRid",
    "ExportJobRunning",
    "ExportJobSource",
    "ExportJobStatus",
    "ExportJobSucceeded",
    "ExportJobTarget",
    "FileRid",
    "FolderRid",
    "FontSize",
    "GenerateTemplateRequest",
    "GenerationJob",
    "GenerationJobFailed",
    "GenerationJobRid",
    "GenerationJobRunning",
    "GenerationJobStatus",
    "GenerationJobSucceeded",
    "GetDocumentResponse",
    "Hyperlink",
    "Inline",
    "List",
    "ListItem",
    "ListItemContent",
    "ListItemInlines",
    "ListType",
    "NestLevel",
    "ObjectCard",
    "ObjectPropertyMarkdown",
    "ObjectPropertyMedia",
    "ObjectPropertyMediaExportConfig",
    "ObjectPropertyMention",
    "ObjectPropertyMentionOntologyFormatting",
    "ObjectReference",
    "ObjectRidSelector",
    "Placeholder",
    "PropertyApiNameSelector",
    "PropertyReference",
    "ResourceMention",
    "SaveDocumentGenerationJobRequest",
    "SaveDocumentResponse",
    "TemplateParameterDateTimeValue",
    "TemplateParameterDateValue",
    "TemplateParameterDoubleValue",
    "TemplateParameterName",
    "TemplateParameterObjectRidValue",
    "TemplateParameterObjectSetRidValue",
    "TemplateParameterStringValue",
    "TemplateParameterValue",
    "TemplateRid",
    "TemplateVersion",
    "TextBlock",
    "TextBlockType",
    "TextFormatting",
    "TextInline",
    "VerticalPositioning",
]
