---
group: 0
kind: 159
id: "0x72C7FAD9"
---
## EVENT_SHOCKING_EQUIPPED_MASK

| | |
|---|---|
| Id | `0x72C7FAD9` |
| Group | 0 |
| Kind (xboxsx-930) | 159 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_EQUIPPED_MASK")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 158 [EVENT_SHOCKING_ENTITY_HOGTIED](EVENT_SHOCKING_ENTITY_HOGTIED.md), kind 160 [EVENT_SHOCKING_EXPLOSION](EVENT_SHOCKING_EXPLOSION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
