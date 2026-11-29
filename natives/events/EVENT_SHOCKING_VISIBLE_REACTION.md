---
group: 0
kind: 244
id: "0xDE2EEE02"
---
## EVENT_SHOCKING_VISIBLE_REACTION

| | |
|---|---|
| Id | `0xDE2EEE02` |
| Group | 0 |
| Kind (xboxsx-930) | 244 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_VISIBLE_REACTION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 243 [EVENT_SHOCKING_UNCONSCIOUS_PED](EVENT_SHOCKING_UNCONSCIOUS_PED.md), kind 245 [EVENT_SHOCKING_VISIBLE_WEAPON](EVENT_SHOCKING_VISIBLE_WEAPON.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
