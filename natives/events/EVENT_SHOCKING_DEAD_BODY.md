---
group: 0
kind: 148
id: "0x33D080D9"
---
## EVENT_SHOCKING_DEAD_BODY

| | |
|---|---|
| Id | `0x33D080D9` |
| Group | 0 |
| Kind (xboxsx-930) | 148 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_DEAD_BODY")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 147 [EVENT_SHOCKING_DANGEROUS_ANIMAL](EVENT_SHOCKING_DANGEROUS_ANIMAL.md), kind 149 [EVENT_SHOCKING_GUARD_DOG_BARKING](EVENT_SHOCKING_GUARD_DOG_BARKING.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
