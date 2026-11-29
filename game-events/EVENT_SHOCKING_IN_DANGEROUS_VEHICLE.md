---
group: 0
kind: 180
id: "0x1783EAF6"
---
## EVENT_SHOCKING_IN_DANGEROUS_VEHICLE

| | |
|---|---|
| Id | `0x1783EAF6` |
| Group | 0 |
| Kind (xboxsx-930) | 180 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_IN_DANGEROUS_VEHICLE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 179 [EVENT_SHOCKING_THROWN_FROM_HORSE](EVENT_SHOCKING_THROWN_FROM_HORSE.md), kind 181 [EVENT_SHOCKING_INJURED_PED](EVENT_SHOCKING_INJURED_PED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
