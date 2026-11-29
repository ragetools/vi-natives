---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _GET_RENDERTARGET_NUM_OF_MODEL

```c
// 0xBB2B5BD41887D70D
unsigned int _GET_RENDERTARGET_NUM_OF_MODEL(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0C3F0",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_RENDERTARGET_NUM_OF_MODEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (model key i64) -> uint: 14171f5c0 finds the model in the same table DAT_1476611a8/b0 and reads a nibble-packed value (14260e320, +0xc & 0xf); scripts test it > 0 on GET_ENTITY_MODEL(entity) before using the render target; the count reading is inferred"
}
```
