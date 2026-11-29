---
group: 0
kind: 220
id: "0x73221D75"
---
## EVENT_SHOCKING_SEEN_INSULT

| | |
|---|---|
| Id | `0x73221D75` |
| Group | 0 |
| Kind (xboxsx-930) | 220 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_SEEN_INSULT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 219 [EVENT_SHOCKING_SEEN_GANG_FIGHT](EVENT_SHOCKING_SEEN_GANG_FIGHT.md), kind 221 [EVENT_SHOCKING_SEEN_MELEE_ACTION](EVENT_SHOCKING_SEEN_MELEE_ACTION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
