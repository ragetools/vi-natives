---
group: 0
kind: 300
id: "0xE472E75C"
---
## EVENT_SADDLE_TRANSFER

| | |
|---|---|
| Id | `0xE472E75C` |
| Group | 0 |
| Kind (xboxsx-930) | 300 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SADDLE_TRANSFER")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 299 [EVENT_MOUNT_REACTION](EVENT_MOUNT_REACTION.md), kind 301 [EVENT_CARRIABLE_UPDATE_CARRY_STATE](EVENT_CARRIABLE_UPDATE_CARRY_STATE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
