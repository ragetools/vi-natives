---
ns: ENTITY
aliases: ["_CLEAR_ENTITY_BLOCKED_CARRY_SLOTS"]
confidence: rage.tools estimate low
---
## _CLEAR_CARRY_SLOTS_OF_ENTITY

```c
// 0xB5E624F346D66A30
void _CLEAR_CARRY_SLOTS_OF_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C06000",
 "calls": 17,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_CLEAR_CARRY_SLOTS_OF_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity): zeroes the three hash slots +0x948/+0x960/+0x978 of component 0x21 that 0x33CE fills. Scripts call it right after _SET_ENTITY_CARRYING_FLAG(entity, 0x40000000000, 0)."
}
```
