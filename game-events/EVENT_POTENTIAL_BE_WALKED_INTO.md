---
group: 0
kind: 113
id: "0xC7894DF9"
---
## EVENT_POTENTIAL_BE_WALKED_INTO

| | |
|---|---|
| Id | `0xC7894DF9` |
| Group | 0 |
| Kind (xboxsx-930) | 113 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_POTENTIAL_BE_WALKED_INTO")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 112 [EVENT_PLAYER_ROBBED_PED](EVENT_PLAYER_ROBBED_PED.md), kind 114 [EVENT_POTENTIAL_BLAST](EVENT_POTENTIAL_BLAST.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
