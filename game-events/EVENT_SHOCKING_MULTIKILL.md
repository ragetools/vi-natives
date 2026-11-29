---
group: 0
kind: 196
id: "0x1FB3C4A0"
---
## EVENT_SHOCKING_MULTIKILL

| | |
|---|---|
| Id | `0x1FB3C4A0` |
| Group | 0 |
| Kind (xboxsx-930) | 196 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_MULTIKILL")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 195 [_0x8B8F7725](_0x8B8F7725.md), kind 197 [EVENT_SHOCKING_NON_VIOLENT_WEAPON_AIMED_AT](EVENT_SHOCKING_NON_VIOLENT_WEAPON_AIMED_AT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
