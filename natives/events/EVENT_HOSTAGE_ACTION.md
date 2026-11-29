---
group: 0
kind: 230
id: "0x309B9784"
---
## EVENT_HOSTAGE_ACTION

| | |
|---|---|
| Id | `0x309B9784` |
| Group | 0 |
| Kind (xboxsx-930) | 230 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_HOSTAGE_ACTION")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 229 [EVENT_SHOCKING_SEEN_PED_INTIMIDATED](EVENT_SHOCKING_SEEN_PED_INTIMIDATED.md), kind 231 [EVENT_SHOCKING_SEEN_VEHICLE_TOWED](EVENT_SHOCKING_SEEN_VEHICLE_TOWED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
