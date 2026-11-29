---
group: 0
kind: 167
id: "0x1DE0D741"
---
## EVENT_SHOCKING_PED_ENTERED_COVER

| | |
|---|---|
| Id | `0x1DE0D741` |
| Group | 0 |
| Kind (xboxsx-930) | 167 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PED_ENTERED_COVER")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 166 [EVENT_SHOCKING_HELICOPTER_OVERHEAD](EVENT_SHOCKING_HELICOPTER_OVERHEAD.md), kind 168 [EVENT_SHOCKING_PED_FALLING](EVENT_SHOCKING_PED_FALLING.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
