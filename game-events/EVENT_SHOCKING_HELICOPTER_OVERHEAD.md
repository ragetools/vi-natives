---
group: 0
kind: 166
id: "0x639E9054"
---
## EVENT_SHOCKING_HELICOPTER_OVERHEAD

| | |
|---|---|
| Id | `0x639E9054` |
| Group | 0 |
| Kind (xboxsx-930) | 166 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_HELICOPTER_OVERHEAD")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 165 [EVENT_SHOT_FIRED](EVENT_SHOT_FIRED.md), kind 167 [EVENT_SHOCKING_PED_ENTERED_COVER](EVENT_SHOCKING_PED_ENTERED_COVER.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
