---
group: 0
kind: 249
id: "0xD8F0302C"
---
## EVENT_SHOCKING_WITNESS_REPORTING

| | |
|---|---|
| Id | `0xD8F0302C` |
| Group | 0 |
| Kind (xboxsx-930) | 249 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_WITNESS_REPORTING")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 248 [EVENT_SHOCKING_WITNESS_CALL_FOR_LAW](EVENT_SHOCKING_WITNESS_CALL_FOR_LAW.md), kind 250 [EVENT_SHOCKING_PED_DROPPED](EVENT_SHOCKING_PED_DROPPED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
