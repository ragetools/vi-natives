---
group: 0
kind: 307
id: "0x627F9E9D"
---
## EVENT_STOP_CONVERSATION

| | |
|---|---|
| Id | `0x627F9E9D` |
| Group | 0 |
| Kind (xboxsx-930) | 307 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_STOP_CONVERSATION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 306 [EVENT_START_CONVERSATION](EVENT_START_CONVERSATION.md), kind 308 [EVENT_MISS_INTENDED_TARGET](EVENT_MISS_INTENDED_TARGET.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
