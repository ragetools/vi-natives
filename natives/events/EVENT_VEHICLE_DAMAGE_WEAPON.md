---
group: 0
kind: 271
id: "0xFAE8B02A"
---
## EVENT_VEHICLE_DAMAGE_WEAPON

| | |
|---|---|
| Id | `0xFAE8B02A` |
| Group | 0 |
| Kind (xboxsx-930) | 271 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_VEHICLE_DAMAGE_WEAPON")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 270 [EVENT_VEHICLE_COLLISION](EVENT_VEHICLE_COLLISION.md), kind 272 [EVENT_VEHICLE_ON_FIRE](EVENT_VEHICLE_ON_FIRE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
