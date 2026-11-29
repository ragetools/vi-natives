---
ns: OBJECT
confidence: rage.tools estimate low
---
## _DOES_ENTITY_HAVE_OBJECT_JOINTS

```c
// 0xE46A622DC81984BA
BOOL _DOES_ENTITY_HAVE_OBJECT_JOINTS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FE460",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "OBJECT::_DOES_ENTITY_HAVE_OBJECT_JOINTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> bool: FUN_14451a380 entity of type 2/3/4, FUN_144e25fa0 -> FUN_14002cd70 on the archetype (+0x38, model type byte +0x155); scripts test it after FIX_OBJECT_FRAGMENT before looping joints 0..7 with 0x3628 / 0xE0D1 / 0x1A90; joint vocabulary of the shipped _LATCH_OBJECT_JOINT"
}
```
