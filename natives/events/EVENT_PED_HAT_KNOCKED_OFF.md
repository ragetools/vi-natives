---
group: 0
kind: 105
id: "0x790E0287"
---
## EVENT_PED_HAT_KNOCKED_OFF

| | |
|---|---|
| Id | `0x790E0287` |
| Group | 0 |
| Kind (xboxsx-930) | 105 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PED_HAT_KNOCKED_OFF")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 104 [EVENT_PLAYER_HAT_REMOVED_AT_SHOP](EVENT_PLAYER_HAT_REMOVED_AT_SHOP.md), kind 106 [_0xFEE4159D](_0xFEE4159D.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
