---
group: 0
kind: 257
id: "0x349C4D9F"
---
## EVENT_RIDER_DISMOUNTED

| | |
|---|---|
| Id | `0x349C4D9F` |
| Group | 0 |
| Kind (xboxsx-930) | 257 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_RIDER_DISMOUNTED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 256 [EVENT_ARMED_PED_APPROACHING](EVENT_ARMED_PED_APPROACHING.md), kind 258 [_0x5E8AEDB5](_0x5E8AEDB5.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
