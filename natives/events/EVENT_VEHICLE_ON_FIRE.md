---
group: 0
kind: 272
id: "0x935EEB9E"
---
## EVENT_VEHICLE_ON_FIRE

| | |
|---|---|
| Id | `0x935EEB9E` |
| Group | 0 |
| Kind (xboxsx-930) | 272 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_VEHICLE_ON_FIRE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 271 [EVENT_VEHICLE_DAMAGE_WEAPON](EVENT_VEHICLE_DAMAGE_WEAPON.md), kind 273 [EVENT_WHISTLING_HEARD](EVENT_WHISTLING_HEARD.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
