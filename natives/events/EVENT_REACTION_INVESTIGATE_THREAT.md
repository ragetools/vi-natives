---
group: 0
kind: 123
id: "0x280860F0"
---
## EVENT_REACTION_INVESTIGATE_THREAT

| | |
|---|---|
| Id | `0x280860F0` |
| Group | 0 |
| Kind (xboxsx-930) | 123 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_REACTION_INVESTIGATE_THREAT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 122 [EVENT_REACTION_COMBAT_VICTORY](EVENT_REACTION_COMBAT_VICTORY.md), kind 124 [EVENT_REVIVED](EVENT_REVIVED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
