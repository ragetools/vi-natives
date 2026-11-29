---
group: 0
kind: 273
id: "0xC12C246E"
---
## EVENT_WHISTLING_HEARD

| | |
|---|---|
| Id | `0xC12C246E` |
| Group | 0 |
| Kind (xboxsx-930) | 273 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_WHISTLING_HEARD")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 272 [EVENT_VEHICLE_ON_FIRE](EVENT_VEHICLE_ON_FIRE.md), kind 274 [EVENT_DISTURBANCE](EVENT_DISTURBANCE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
