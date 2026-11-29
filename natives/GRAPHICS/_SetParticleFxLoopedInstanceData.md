---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_PARTICLE_FX_LOOPED_INSTANCE_DATA

```c
// 0xB1E7B22CB8441C23
void _SET_PARTICLE_FX_LOOPED_INSTANCE_DATA(int p0, BOOL p1, BOOL p2, Entity p3, int p4, Any p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x03C181D0",
 "calls": 29,
 "arg_cells": 7,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_PARTICLE_FX_LOOPED_INSTANCE_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (fx handle, BOOL enable, BOOL, optional {Vector3, BOOL set}): FUN_142985710 stores the vector (default 1.0 each) as four halves at +0xc48 of the looped effect instance and bits 19/20 of +0x3bc; bracket SET_PARTICLE_FX_LOOPED_FAR_CLIP_DIST..SET_PARTICLE_FX_LOOPED_OFFSETS; what the vector means is unknown"
}
```
