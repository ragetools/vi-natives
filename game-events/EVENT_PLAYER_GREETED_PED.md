---
group: 0
kind: 94
id: "0x12AB59DE"
---
## EVENT_PLAYER_GREETED_PED

| | |
|---|---|
| Id | `0x12AB59DE` |
| Group | 0 |
| Kind (xboxsx-930) | 94 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PLAYER_GREETED_PED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 93 [EVENT_PLAYER_ESCALATED_PED](EVENT_PLAYER_ESCALATED_PED.md), kind 95 [_0xDA67DA53](_0xDA67DA53.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
