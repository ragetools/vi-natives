---
group: 0
kind: 248
id: "0x188FF3BD"
---
## EVENT_SHOCKING_WITNESS_CALL_FOR_LAW

| | |
|---|---|
| Id | `0x188FF3BD` |
| Group | 0 |
| Kind (xboxsx-930) | 248 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_WITNESS_CALL_FOR_LAW")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 247 [EVENT_SHOCKING_WEAPON_DRAWN](EVENT_SHOCKING_WEAPON_DRAWN.md), kind 249 [EVENT_SHOCKING_WITNESS_REPORTING](EVENT_SHOCKING_WITNESS_REPORTING.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
