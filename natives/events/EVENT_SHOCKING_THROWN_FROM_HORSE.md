---
group: 0
kind: 179
id: "0x35A71062"
---
## EVENT_SHOCKING_THROWN_FROM_HORSE

| | |
|---|---|
| Id | `0x35A71062` |
| Group | 0 |
| Kind (xboxsx-930) | 179 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_THROWN_FROM_HORSE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 178 [EVENT_SHOCKING_HORSE_FLEE_FROM_PLAYER_PROMPT](EVENT_SHOCKING_HORSE_FLEE_FROM_PLAYER_PROMPT.md), kind 180 [EVENT_SHOCKING_IN_DANGEROUS_VEHICLE](EVENT_SHOCKING_IN_DANGEROUS_VEHICLE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
