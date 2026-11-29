---
group: 0
kind: 75
id: "0x090A2CD5"
---
## EVENT_ON_FIRE

| | |
|---|---|
| Id | `0x090A2CD5` |
| Group | 0 |
| Kind (xboxsx-930) | 75 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ON_FIRE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 74 [EVENT_OBJECT_COLLISION](EVENT_OBJECT_COLLISION.md), kind 76 [EVENT_HITCHING_POST](EVENT_HITCHING_POST.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
