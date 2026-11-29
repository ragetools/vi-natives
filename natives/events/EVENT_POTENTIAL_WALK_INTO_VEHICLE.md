---
group: 0
kind: 118
id: "0x7C53B7B0"
---
## EVENT_POTENTIAL_WALK_INTO_VEHICLE

| | |
|---|---|
| Id | `0x7C53B7B0` |
| Group | 0 |
| Kind (xboxsx-930) | 118 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_POTENTIAL_WALK_INTO_VEHICLE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 117 [EVENT_POTENTIAL_WALK_INTO_OBJECT](EVENT_POTENTIAL_WALK_INTO_OBJECT.md), kind 119 [EVENT_PROVIDING_COVER](EVENT_PROVIDING_COVER.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
