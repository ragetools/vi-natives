---
group: 0
kind: 81
id: "0x599237A0"
---
## EVENT_BUILDING_ALARM

| | |
|---|---|
| Id | `0x599237A0` |
| Group | 0 |
| Kind (xboxsx-930) | 81 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_BUILDING_ALARM")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 80 [EVENT_LOCKED_DOOR](EVENT_LOCKED_DOOR.md), kind 82 [_0xCB0F7744](_0xCB0F7744.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
