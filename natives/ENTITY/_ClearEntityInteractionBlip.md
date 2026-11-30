---
ns: ENTITY
aliases: ["_CLEAR_ENTITY_ATTACHED_BLIP"]
confidence: rage.tools estimate low
---
## _CLEAR_ENTITY_INTERACTION_BLIP

```c
// 0x1EF22F2F686C14C4
void _CLEAR_ENTITY_INTERACTION_BLIP(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C06100",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_CLEAR_ENTITY_INTERACTION_BLIP",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity): zeroes +0xb60 of the +0x1e0 extension of the entity component (byte 0x40a) that the slotted clears 0x7151/0x5F1B/0xD92F/0x1943 also use. Noun is a guess."
}
```
