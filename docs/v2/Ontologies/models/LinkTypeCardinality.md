# LinkTypeCardinality

The cardinality of a link type as a whole, as opposed to the cardinality of one side of the link type
(see LinkTypeSideCardinality):
- `ONE_TO_MANY`: A link type defined by a foreign key property on an object type. This includes
  one-to-one link types.
- `MANY_TO_MANY`: A link type backed by a dataset containing pairs of object primary keys.
- `OBJECT_BACKED`: A link type backed by an object type that connects the two endpoint object types
  through many-to-one links. The backing object can hold additional metadata about the relationship.
  See [object-backed links](https://www.palantir.com/docs/foundry/object-link-types/create-link-type#objectbacked-links).
- `UNKNOWN`: The link type cardinality could not be determined.


| **Value** |
| --------- |
| `"ONE_TO_MANY"` |
| `"MANY_TO_MANY"` |
| `"OBJECT_BACKED"` |
| `"UNKNOWN"` |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
