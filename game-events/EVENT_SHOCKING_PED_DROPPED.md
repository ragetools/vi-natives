---
group: 0
kind: 250
id: "0x825C9160"
---
## EVENT_SHOCKING_PED_DROPPED

| | |
|---|---|
| Id | `0x825C9160` |
| Group | 0 |
| Kind (xboxsx-930) | 250 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PED_DROPPED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 249 [EVENT_SHOCKING_WITNESS_REPORTING](EVENT_SHOCKING_WITNESS_REPORTING.md), kind 251 [EVENT_SHOCKING_BAIT_DROPPED](EVENT_SHOCKING_BAIT_DROPPED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
