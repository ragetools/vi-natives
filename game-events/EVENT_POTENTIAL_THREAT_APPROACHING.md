---
group: 0
kind: 255
id: "0xCC3D4DA0"
---
## EVENT_POTENTIAL_THREAT_APPROACHING

| | |
|---|---|
| Id | `0xCC3D4DA0` |
| Group | 0 |
| Kind (xboxsx-930) | 255 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_POTENTIAL_THREAT_APPROACHING")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 254 [EVENT_POTENTIAL_CRIME](EVENT_POTENTIAL_CRIME.md), kind 256 [EVENT_ARMED_PED_APPROACHING](EVENT_ARMED_PED_APPROACHING.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
