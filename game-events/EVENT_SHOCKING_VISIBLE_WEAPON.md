---
group: 0
kind: 245
id: "0x76C8628C"
---
## EVENT_SHOCKING_VISIBLE_WEAPON

| | |
|---|---|
| Id | `0x76C8628C` |
| Group | 0 |
| Kind (xboxsx-930) | 245 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_VISIBLE_WEAPON")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 244 [EVENT_SHOCKING_VISIBLE_REACTION](EVENT_SHOCKING_VISIBLE_REACTION.md), kind 246 [EVENT_SHOCKING_VISIBLE_LIT_EXPLOSIVE](EVENT_SHOCKING_VISIBLE_LIT_EXPLOSIVE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
