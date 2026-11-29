---
group: 0
kind: 117
id: "0x76DF39D5"
---
## EVENT_POTENTIAL_WALK_INTO_OBJECT

| | |
|---|---|
| Id | `0x76DF39D5` |
| Group | 0 |
| Kind (xboxsx-930) | 117 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_POTENTIAL_WALK_INTO_OBJECT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 116 [EVENT_POTENTIAL_WALK_INTO_FIRE](EVENT_POTENTIAL_WALK_INTO_FIRE.md), kind 118 [EVENT_POTENTIAL_WALK_INTO_VEHICLE](EVENT_POTENTIAL_WALK_INTO_VEHICLE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
