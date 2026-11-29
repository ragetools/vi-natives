---
group: 0
kind: 221
id: "0xF5C6180C"
---
## EVENT_SHOCKING_SEEN_MELEE_ACTION

| | |
|---|---|
| Id | `0xF5C6180C` |
| Group | 0 |
| Kind (xboxsx-930) | 221 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_SEEN_MELEE_ACTION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 220 [EVENT_SHOCKING_SEEN_INSULT](EVENT_SHOCKING_SEEN_INSULT.md), kind 222 [EVENT_VEHICLE_BURNOUT](EVENT_VEHICLE_BURNOUT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
