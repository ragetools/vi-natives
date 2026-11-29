---
group: 0
kind: 18
id: "0x52348D75"
---
## EVENT_ANIMAL_TAMING_CALLOUT

| | |
|---|---|
| Id | `0x52348D75` |
| Group | 0 |
| Kind (xboxsx-930) | 18 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ANIMAL_TAMING_CALLOUT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 17 [EVENT_ANIMAL_RESPONDED_TO_THREAT](EVENT_ANIMAL_RESPONDED_TO_THREAT.md), kind 19 [EVENT_ANIMAL_PROVOKED](EVENT_ANIMAL_PROVOKED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
