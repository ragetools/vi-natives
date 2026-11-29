---
group: 0
kind: 222
id: "0x17A52FFA"
---
## EVENT_VEHICLE_BURNOUT

| | |
|---|---|
| Id | `0x17A52FFA` |
| Group | 0 |
| Kind (xboxsx-930) | 222 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_VEHICLE_BURNOUT")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 221 [EVENT_SHOCKING_SEEN_MELEE_ACTION](EVENT_SHOCKING_SEEN_MELEE_ACTION.md), kind 223 [EVENT_SHOCKING_INTERESTING_MELEE_FIGHT](EVENT_SHOCKING_INTERESTING_MELEE_FIGHT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
