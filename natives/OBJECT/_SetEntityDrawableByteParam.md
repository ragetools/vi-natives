---
ns: OBJECT
aliases: ["_SET_OBJECT_BURN_LEVEL"]
confidence: rage.tools estimate low
---
## _SET_ENTITY_DRAWABLE_BYTE_PARAM

```c
// 0x2324453AD86839CC
void _SET_ENTITY_DRAWABLE_BYTE_PARAM(Entity p0, float p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04C16A80",
 "calls": 12,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_ENTITY_DRAWABLE_BYTE_PARAM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: object (+0x28 drawable) -> component 9 (1450705c0): the bool picks 144f425f0 (bits 24..31) or 144f42640 (bits 16..23) of +0x20, written with the float arg clamped to [0,1] times 255; between SET_ACTIVATE_OBJECT_PHYSICS_AS_SOON_AS_IT_IS_UNFROZEN and SET_FORCE_OBJECT_THIS_FRAME; the channel meaning is not identified"
}
```
