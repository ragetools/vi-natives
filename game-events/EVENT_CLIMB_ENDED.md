---
group: 0
kind: 550
id: "0x909E231A"
---
## EVENT_CLIMB_ENDED

| | |
|---|---|
| Id | `0x909E231A` |
| Group | 0 |
| Kind (xboxsx-930) | 550 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_CLIMB_ENDED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 549 [EVENT_CLIMB_STARTED](EVENT_CLIMB_STARTED.md), kind 551 [_0x1BD74A45](_0x1BD74A45.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
