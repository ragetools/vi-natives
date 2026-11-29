---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_LIQUID_LEVEL_FOR_ENTITY

```c
// 0xDB504285E131FEF9
void _SET_LIQUID_LEVEL_FOR_ENTITY(Entity p0, float p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C15680",
 "calls": 15,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_LIQUID_LEVEL_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, float, float): archetype (+0x28) extension 0x11 (FUN_1450705d0) +0x88 gets the two floats at +4/+8 (FUN_14144aee0); values 0..1 (0.75, 0.8, 1-x); neighbour _SET_MATERIAL_FILL_LEVEL_FOR_ENTITY suggested the noun, a guess"
}
```
