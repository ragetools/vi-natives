---
group: 0
kind: 321
id: "0x7D1EF05A"
---
## EVENT_ITEM_PROMPT_INFO_REQUEST

| | |
|---|---|
| Id | `0x7D1EF05A` |
| Group | 0 |
| Kind (xboxsx-930) | 321 |
| Seen while the game ran | yes |
| Data size | 28 bytes |

The id is `joaat("EVENT_ITEM_PROMPT_INFO_REQUEST")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 320 [_0x8CB61765](_0x8CB61765.md), kind 322 [EVENT_CARRIABLE_PROMPT_INFO_REQUEST](EVENT_CARRIABLE_PROMPT_INFO_REQUEST.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`, `size` up to 28.
