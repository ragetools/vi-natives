---
group: 0
kind: 177
id: "0x0C2EF0EA"
---
## EVENT_SHOCKING_HORSE_REARED

| | |
|---|---|
| Id | `0x0C2EF0EA` |
| Group | 0 |
| Kind (xboxsx-930) | 177 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_HORSE_REARED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 176 [EVENT_SHOCKING_HORN_SOUNDED](EVENT_SHOCKING_HORN_SOUNDED.md), kind 178 [EVENT_SHOCKING_HORSE_FLEE_FROM_PLAYER_PROMPT](EVENT_SHOCKING_HORSE_FLEE_FROM_PLAYER_PROMPT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
