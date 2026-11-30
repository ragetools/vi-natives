---
ns: OBJECT
confidence: rage.tools exe-ghidra-medium
---
## _SET_OBJECT_EFFECT_PARAM_BOOL

```c
// 0xF96D5A8E41EFEA9D
void _SET_OBJECT_EFFECT_PARAM_BOOL(Entity p0, Hash group, Hash p2, BOOL value);
```

## Parameters
* **p0**:
* **group**:
* **p2**:
* **value**:

## Research
```json
{
 "rva": "0x04C17000",
 "calls": 17,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "Entity component 144d9fa40 (same as _GET_OBJECT_EFFECT_PARAM_FLOAT), current render-buffer slot, writes bool into a (group<<32|name) keyed param map; scripts pass group 0x2DEEFADD with name hashes; bool twin of 0x95D8 float/0x76F4 int",
 "estimate": "OBJECT::_SET_OBJECT_EFFECT_PARAM_BOOL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: entity -> component 144d9fa40, slot chosen through the render-buffer index DAT_14abc3b18 (6 bytes, 0x1E = none) -> 144f7bd40(slot+0xa8, (name<<32)|group, value, 1); callers pass group 0x2DEEFADD and names 0x41A508E6 / 0x267D2908; 0x95D8 next is the float twin; between SET_OBJECT_ALLOW_LOW_LOD_BUOYANCY and SET_OBJECT_FORCE_VEHICLES_TO_AVOID"
}
```
