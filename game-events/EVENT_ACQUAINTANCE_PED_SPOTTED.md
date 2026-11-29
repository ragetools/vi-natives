---
group: 0
kind: 354
id: "0xCD84C5BA"
---
## EVENT_ACQUAINTANCE_PED_SPOTTED

| | |
|---|---|
| Id | `0xCD84C5BA` |
| Group | 0 |
| Kind (xboxsx-930) | 354 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ACQUAINTANCE_PED_SPOTTED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 353 [_0xD0CB2BCA](_0xD0CB2BCA.md), kind 355 [EVENT_REGION_CHANGED](EVENT_REGION_CHANGED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
