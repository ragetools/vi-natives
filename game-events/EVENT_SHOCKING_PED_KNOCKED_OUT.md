---
group: 0
kind: 173
id: "0xAAF9BD68"
---
## EVENT_SHOCKING_PED_KNOCKED_OUT

| | |
|---|---|
| Id | `0xAAF9BD68` |
| Group | 0 |
| Kind (xboxsx-930) | 173 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PED_KNOCKED_OUT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 172 [EVENT_SHOCKING_PED_KNOCKED_INTO_BY_PLAYER](EVENT_SHOCKING_PED_KNOCKED_INTO_BY_PLAYER.md), kind 174 [EVENT_SHOCKING_PED_LEAPT_TO_TRANSPORT](EVENT_SHOCKING_PED_LEAPT_TO_TRANSPORT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
