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
 "estimate_evidence": "Looped ptfx handle resolved like other SET_PARTICLE_FX_LOOPED_*; shared setter with SET_PARTICLE_FX_LOOPED_SCALE stores a half-float vector at +0xc48 and bits 19/20 of +0x3bc; scripts call (fx,1,0,default) after START."
}
```
