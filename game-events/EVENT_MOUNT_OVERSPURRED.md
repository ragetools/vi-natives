---
group: 0
kind: 305
id: "0x61A674E4"
---
## EVENT_MOUNT_OVERSPURRED

| | |
|---|---|
| Id | `0x61A674E4` |
| Group | 0 |
| Kind (xboxsx-930) | 305 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_MOUNT_OVERSPURRED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 304 [EVENT_BUCKED_OFF](EVENT_BUCKED_OFF.md), kind 306 [EVENT_START_CONVERSATION](EVENT_START_CONVERSATION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
