---
group: 0
kind: 57
id: "0x5BAEEBD0"
---
## EVENT_IN_WATER

| | |
|---|---|
| Id | `0x5BAEEBD0` |
| Group | 0 |
| Kind (xboxsx-930) | 57 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_IN_WATER")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 56 [EVENT_IN_AIR](EVENT_IN_AIR.md), kind 58 [EVENT_KNOCKEDOUT](EVENT_KNOCKEDOUT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
