---
group: 0
kind: 70
id: "0x3DAAE95B"
---
## EVENT_MOUNTED_COLLISION

| | |
|---|---|
| Id | `0x3DAAE95B` |
| Group | 0 |
| Kind (xboxsx-930) | 70 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_MOUNTED_COLLISION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 69 [EVENT_MELEE_ACTION](EVENT_MELEE_ACTION.md), kind 71 [EVENT_MUST_LEAVE_BOAT](EVENT_MUST_LEAVE_BOAT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
