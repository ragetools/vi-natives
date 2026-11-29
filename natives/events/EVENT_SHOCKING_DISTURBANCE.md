---
group: 0
kind: 130
id: "0x0959CFC4"
---
## EVENT_SHOCKING_DISTURBANCE

| | |
|---|---|
| Id | `0x0959CFC4` |
| Group | 0 |
| Kind (xboxsx-930) | 130 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_DISTURBANCE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 129 [EVENT_SHOCKING_BEAT_DANGEROUS](EVENT_SHOCKING_BEAT_DANGEROUS.md), kind 131 [EVENT_SHOCKING_BEAT_DISTURBING](EVENT_SHOCKING_BEAT_DISTURBING.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
