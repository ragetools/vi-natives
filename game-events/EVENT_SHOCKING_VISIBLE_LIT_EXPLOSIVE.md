---
group: 0
kind: 246
id: "0x1E6BE82C"
---
## EVENT_SHOCKING_VISIBLE_LIT_EXPLOSIVE

| | |
|---|---|
| Id | `0x1E6BE82C` |
| Group | 0 |
| Kind (xboxsx-930) | 246 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_VISIBLE_LIT_EXPLOSIVE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 245 [EVENT_SHOCKING_VISIBLE_WEAPON](EVENT_SHOCKING_VISIBLE_WEAPON.md), kind 247 [EVENT_SHOCKING_WEAPON_DRAWN](EVENT_SHOCKING_WEAPON_DRAWN.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
