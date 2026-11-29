---
group: 0
kind: 188
id: "0x73DBE22C"
---
## EVENT_SHOCKING_MELEE_FIGHT

| | |
|---|---|
| Id | `0x73DBE22C` |
| Group | 0 |
| Kind (xboxsx-930) | 188 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_MELEE_FIGHT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 187 [EVENT_SHOCKING_MAD_DRIVER_BICYCLE](EVENT_SHOCKING_MAD_DRIVER_BICYCLE.md), kind 189 [EVENT_SHOCKING_ITEM_STOLEN](EVENT_SHOCKING_ITEM_STOLEN.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
