---
group: 0
kind: 344
id: "0xFEF81BA0"
---
## EVENT_PROCEDURAL_REACTION

| | |
|---|---|
| Id | `0xFEF81BA0` |
| Group | 0 |
| Kind (xboxsx-930) | 344 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PROCEDURAL_REACTION")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 343 [EVENT_SHOCKING_REACTION_TEST_ACTIVE_LOOK](EVENT_SHOCKING_REACTION_TEST_ACTIVE_LOOK.md), kind 345 [EVENT_UNIT_TEST_SCENARIO_EXIT](EVENT_UNIT_TEST_SCENARIO_EXIT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
