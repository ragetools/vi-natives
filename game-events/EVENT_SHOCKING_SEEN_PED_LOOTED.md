---
group: 0
kind: 227
id: "0x68545E5E"
---
## EVENT_SHOCKING_SEEN_PED_LOOTED

| | |
|---|---|
| Id | `0x68545E5E` |
| Group | 0 |
| Kind (xboxsx-930) | 227 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_SEEN_PED_LOOTED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 226 [EVENT_SHOCKING_SEEN_PED_KILLED](EVENT_SHOCKING_SEEN_PED_KILLED.md), kind 228 [EVENT_SHOCKING_SEEN_PED_ROBBED](EVENT_SHOCKING_SEEN_PED_ROBBED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
