---
group: 0
kind: 345
id: "0xB6C5B407"
---
## EVENT_UNIT_TEST_SCENARIO_EXIT

| | |
|---|---|
| Id | `0xB6C5B407` |
| Group | 0 |
| Kind (xboxsx-930) | 345 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_UNIT_TEST_SCENARIO_EXIT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 344 [EVENT_PROCEDURAL_REACTION](EVENT_PROCEDURAL_REACTION.md), kind 346 [_0x571D4386](_0x571D4386.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
