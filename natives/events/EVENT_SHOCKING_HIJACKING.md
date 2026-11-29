---
group: 0
kind: 175
id: "0x09099FC1"
---
## EVENT_SHOCKING_HIJACKING

| | |
|---|---|
| Id | `0x09099FC1` |
| Group | 0 |
| Kind (xboxsx-930) | 175 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_HIJACKING")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 174 [EVENT_SHOCKING_PED_LEAPT_TO_TRANSPORT](EVENT_SHOCKING_PED_LEAPT_TO_TRANSPORT.md), kind 176 [EVENT_SHOCKING_HORN_SOUNDED](EVENT_SHOCKING_HORN_SOUNDED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
