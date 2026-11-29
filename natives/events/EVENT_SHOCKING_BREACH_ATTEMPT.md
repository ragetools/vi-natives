---
group: 0
kind: 143
id: "0x89459A9E"
---
## EVENT_SHOCKING_BREACH_ATTEMPT

| | |
|---|---|
| Id | `0x89459A9E` |
| Group | 0 |
| Kind (xboxsx-930) | 143 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_BREACH_ATTEMPT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 142 [EVENT_SHOCKING_BICYCLE_CRASH](EVENT_SHOCKING_BICYCLE_CRASH.md), kind 144 [EVENT_SHOCKING_CAR_PILE_UP](EVENT_SHOCKING_CAR_PILE_UP.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
