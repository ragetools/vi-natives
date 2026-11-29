---
group: 0
kind: 369
id: "0x10F9309A"
---
## EVENT_CONTENT_REGISTRATION

| | |
|---|---|
| Id | `0x10F9309A` |
| Group | 0 |
| Kind (xboxsx-930) | 369 |
| Seen while the game ran | yes |
| Data size | unknown |

The id is `joaat("EVENT_CONTENT_REGISTRATION")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 368 [_0xD9FD0488](_0xD9FD0488.md), kind 370 [EVENT_CONTENT_VALIDATION](EVENT_CONTENT_VALIDATION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
