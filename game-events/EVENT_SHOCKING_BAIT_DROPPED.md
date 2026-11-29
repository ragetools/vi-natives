---
group: 0
kind: 251
id: "0x869B8564"
---
## EVENT_SHOCKING_BAIT_DROPPED

| | |
|---|---|
| Id | `0x869B8564` |
| Group | 0 |
| Kind (xboxsx-930) | 251 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_BAIT_DROPPED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 250 [EVENT_SHOCKING_PED_DROPPED](EVENT_SHOCKING_PED_DROPPED.md), kind 252 [EVENT_SHOCKING_PLAYER_DUEL](EVENT_SHOCKING_PLAYER_DUEL.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
