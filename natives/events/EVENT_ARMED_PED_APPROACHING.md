---
group: 0
kind: 256
id: "0x36BFB752"
---
## EVENT_ARMED_PED_APPROACHING

| | |
|---|---|
| Id | `0x36BFB752` |
| Group | 0 |
| Kind (xboxsx-930) | 256 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ARMED_PED_APPROACHING")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 255 [EVENT_POTENTIAL_THREAT_APPROACHING](EVENT_POTENTIAL_THREAT_APPROACHING.md), kind 257 [EVENT_RIDER_DISMOUNTED](EVENT_RIDER_DISMOUNTED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
