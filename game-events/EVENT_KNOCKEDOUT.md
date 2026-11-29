---
group: 0
kind: 58
id: "0xAAB956CC"
---
## EVENT_KNOCKEDOUT

| | |
|---|---|
| Id | `0xAAB956CC` |
| Group | 0 |
| Kind (xboxsx-930) | 58 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_KNOCKEDOUT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 57 [EVENT_IN_WATER](EVENT_IN_WATER.md), kind 59 [EVENT_DOWNED](EVENT_DOWNED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
