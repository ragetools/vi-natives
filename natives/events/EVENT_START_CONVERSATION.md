---
group: 0
kind: 306
id: "0x043D3DFB"
---
## EVENT_START_CONVERSATION

| | |
|---|---|
| Id | `0x043D3DFB` |
| Group | 0 |
| Kind (xboxsx-930) | 306 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_START_CONVERSATION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 305 [EVENT_MOUNT_OVERSPURRED](EVENT_MOUNT_OVERSPURRED.md), kind 307 [EVENT_STOP_CONVERSATION](EVENT_STOP_CONVERSATION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
