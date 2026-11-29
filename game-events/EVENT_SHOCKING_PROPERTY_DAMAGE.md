---
group: 0
kind: 212
id: "0x9AEB6443"
---
## EVENT_SHOCKING_PROPERTY_DAMAGE

| | |
|---|---|
| Id | `0x9AEB6443` |
| Group | 0 |
| Kind (xboxsx-930) | 212 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PROPERTY_DAMAGE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 211 [EVENT_SHOCKING_POTENTIAL_BLAST](EVENT_SHOCKING_POTENTIAL_BLAST.md), kind 213 [EVENT_SHOCKING_REACTION_TEST_LOW](EVENT_SHOCKING_REACTION_TEST_LOW.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
