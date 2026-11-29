---
group: 0
kind: 174
id: "0x68F31E63"
---
## EVENT_SHOCKING_PED_LEAPT_TO_TRANSPORT

| | |
|---|---|
| Id | `0x68F31E63` |
| Group | 0 |
| Kind (xboxsx-930) | 174 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PED_LEAPT_TO_TRANSPORT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 173 [EVENT_SHOCKING_PED_KNOCKED_OUT](EVENT_SHOCKING_PED_KNOCKED_OUT.md), kind 175 [EVENT_SHOCKING_HIJACKING](EVENT_SHOCKING_HIJACKING.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
