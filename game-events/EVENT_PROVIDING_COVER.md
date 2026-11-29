---
group: 0
kind: 119
id: "0xEE65D5C7"
---
## EVENT_PROVIDING_COVER

| | |
|---|---|
| Id | `0xEE65D5C7` |
| Group | 0 |
| Kind (xboxsx-930) | 119 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PROVIDING_COVER")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 118 [EVENT_POTENTIAL_WALK_INTO_VEHICLE](EVENT_POTENTIAL_WALK_INTO_VEHICLE.md), kind 120 [EVENT_PULLED_FROM_MOUNT](EVENT_PULLED_FROM_MOUNT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
