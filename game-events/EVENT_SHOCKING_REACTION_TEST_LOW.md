---
group: 0
kind: 213
id: "0x8BB61173"
---
## EVENT_SHOCKING_REACTION_TEST_LOW

| | |
|---|---|
| Id | `0x8BB61173` |
| Group | 0 |
| Kind (xboxsx-930) | 213 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_REACTION_TEST_LOW")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 212 [EVENT_SHOCKING_PROPERTY_DAMAGE](EVENT_SHOCKING_PROPERTY_DAMAGE.md), kind 214 [EVENT_SHOCKING_REACTION_TEST_MEDIUM](EVENT_SHOCKING_REACTION_TEST_MEDIUM.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
