---
group: 0
kind: 308
id: "0xDE1126F3"
---
## EVENT_MISS_INTENDED_TARGET

| | |
|---|---|
| Id | `0xDE1126F3` |
| Group | 0 |
| Kind (xboxsx-930) | 308 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_MISS_INTENDED_TARGET")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 307 [EVENT_STOP_CONVERSATION](EVENT_STOP_CONVERSATION.md), kind 309 [EVENT_CALM_PED](EVENT_CALM_PED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
