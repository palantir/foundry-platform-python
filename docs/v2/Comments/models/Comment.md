# Comment

Comment

## Properties
| Name | Type | Required | Description |
| ------------ | ------------- | ------------- | ------------- |
**id** | CommentId | Yes | The unique identifier for this comment. |
**text** | CommentText | Yes | The user-entered text content of the comment. |
**user_references** | List[UserId] | Yes | List of users mentioned in this comment. |
**group_references** | List[GroupId] | Yes | List of groups mentioned in this comment. |
**parent_comment_id** | Optional[CommentId] | No | If this comment is a reply to another comment, this contains the ID of the parent comment.  |
**reactions** | List[CommentReaction] | Yes | List of reactions on this comment. |
**created_by** | CreatedBy | Yes | The user who created this comment. |
**created_time** | CreatedTime | Yes | The timestamp when this comment was created. |
**updated_by** | UpdatedBy | Yes | The user who last updated this comment. |
**updated_time** | UpdatedTime | Yes | The timestamp when this comment was last updated. |


[[Back to Model list]](../../../../README.md#models-v2-link) [[Back to API list]](../../../../README.md#apis-v2-link) [[Back to README]](../../../../README.md)
