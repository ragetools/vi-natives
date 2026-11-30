---
ns: OBJECT
aliases: ["_SET_OBJECT_BURN_LEVEL", "_SET_ENTITY_DRAWABLE_BYTE_PARAM"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_ENTITY_BURN_LEVEL

```c
// 0x2324453AD86839CC
void _SET_ENTITY_BURN_LEVEL(Object p0, float level, BOOL burn);
```

## Parameters
* **p0**:
* **level**:
* **burn**:

## Research
```json
{
 "rva": "0x04C16A80",
 "calls": 12,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Object drawable component 9: the float clamped to [0,1]*255 is written to bits 24..31 (bool true) or 16..23 of +0x20 and the instance marked dirty; scripts pass a clamped burn progress with 1 (a script dump calls it _SET_OBJECT_BURN_LEVEL).",
 "estimate": "OBJECT::_SET_ENTITY_DRAWABLE_BYTE_PARAM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: object (+0x28 drawable) -> component 9 (1450705c0): the bool picks 144f425f0 (bits 24..31) or 144f42640 (bits 16..23) of +0x20, written with the float arg clamped to [0,1] times 255; between SET_ACTIVATE_OBJECT_PHYSICS_AS_SOON_AS_IT_IS_UNFROZEN and SET_FORCE_OBJECT_THIS_FRAME; the channel meaning is not identified"
}
```
