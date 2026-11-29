---
group: 0
kind: 189
id: "0xBD536118"
---
## EVENT_SHOCKING_ITEM_STOLEN

| | |
|---|---|
| Id | `0xBD536118` |
| Group | 0 |
| Kind (xboxsx-930) | 189 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_ITEM_STOLEN")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 188 [EVENT_SHOCKING_MELEE_FIGHT](EVENT_SHOCKING_MELEE_FIGHT.md), kind 190 [_0xDADC8A7D](_0xDADC8A7D.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
