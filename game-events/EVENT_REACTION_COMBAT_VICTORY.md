---
group: 0
kind: 122
id: "0xC2F56A5B"
---
## EVENT_REACTION_COMBAT_VICTORY

| | |
|---|---|
| Id | `0xC2F56A5B` |
| Group | 0 |
| Kind (xboxsx-930) | 122 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_REACTION_COMBAT_VICTORY")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 121 [EVENT_RAN_OVER_PED](EVENT_RAN_OVER_PED.md), kind 123 [EVENT_REACTION_INVESTIGATE_THREAT](EVENT_REACTION_INVESTIGATE_THREAT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
