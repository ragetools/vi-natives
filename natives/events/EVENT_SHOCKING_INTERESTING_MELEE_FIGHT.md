---
group: 0
kind: 223
id: "0x2CA3408A"
---
## EVENT_SHOCKING_INTERESTING_MELEE_FIGHT

| | |
|---|---|
| Id | `0x2CA3408A` |
| Group | 0 |
| Kind (xboxsx-930) | 223 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_INTERESTING_MELEE_FIGHT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 222 [EVENT_VEHICLE_BURNOUT](EVENT_VEHICLE_BURNOUT.md), kind 224 [EVENT_SHOCKING_ABANDONED_VEHICLE](EVENT_SHOCKING_ABANDONED_VEHICLE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
