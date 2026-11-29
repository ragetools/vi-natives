---
ns: GRAPHICS
aliases: ["_SET_PARTICLE_FX_LOOPED_DIRECTION"]
confidence: rage.tools exe-behaviour+list
---
## SET_PARTICLE_FX_LOOPED_EMITTER_SIZE

```c
// 0x0D96F281DFAF76C5
void SET_PARTICLE_FX_LOOPED_EMITTER_SIZE(int p0, BOOL p1, Entity p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C180D0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(looped fx id, BOOL, 16-byte vector) -> 142985690: looped fx 142985510 -> instance 144e40400(+0x18), +0x3a0 = BOOL ? vector : zero, the GTA V command's (id, isOverridden, overrideSize); the only call site passes 1 and Global_190 = (0.4,0.4,0.4) right after LOOPED_SCALE/FAR_CLIP_DIST/ALPHA; sorts LOOPED_COLOUR < EMITTER_SIZE < EVOLUTION; sole candidate"
}
```
