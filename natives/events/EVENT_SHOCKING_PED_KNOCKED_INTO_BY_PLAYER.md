---
group: 0
kind: 172
id: "0x633778E2"
---
## EVENT_SHOCKING_PED_KNOCKED_INTO_BY_PLAYER

| | |
|---|---|
| Id | `0x633778E2` |
| Group | 0 |
| Kind (xboxsx-930) | 172 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PED_KNOCKED_INTO_BY_PLAYER")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 171 [EVENT_SHOCKING_PLAYER_CLIMB](EVENT_SHOCKING_PLAYER_CLIMB.md), kind 173 [EVENT_SHOCKING_PED_KNOCKED_OUT](EVENT_SHOCKING_PED_KNOCKED_OUT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
