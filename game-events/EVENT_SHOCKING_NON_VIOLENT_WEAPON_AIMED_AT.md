---
group: 0
kind: 197
id: "0xB058C3DC"
---
## EVENT_SHOCKING_NON_VIOLENT_WEAPON_AIMED_AT

| | |
|---|---|
| Id | `0xB058C3DC` |
| Group | 0 |
| Kind (xboxsx-930) | 197 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_NON_VIOLENT_WEAPON_AIMED_AT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 196 [EVENT_SHOCKING_MULTIKILL](EVENT_SHOCKING_MULTIKILL.md), kind 198 [EVENT_SHOCKING_PAIN_VOCALIZATION](EVENT_SHOCKING_PAIN_VOCALIZATION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
