---
group: 0
kind: 282
id: "0x81076D3B"
---
## EVENT_WITHIN_GUN_COMBAT_AREA

| | |
|---|---|
| Id | `0x81076D3B` |
| Group | 0 |
| Kind (xboxsx-930) | 282 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_WITHIN_GUN_COMBAT_AREA")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 281 [EVENT_VEHICLE_DESTROYED](EVENT_VEHICLE_DESTROYED.md), kind 283 [EVENT_WITHIN_LAW_RESPONSE_AREA](EVENT_WITHIN_LAW_RESPONSE_AREA.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
