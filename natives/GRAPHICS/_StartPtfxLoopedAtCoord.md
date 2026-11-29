---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _START_PTFX_LOOPED_AT_COORD

```c
// 0x98DF1D7AC33CD18C
int _START_PTFX_LOOPED_AT_COORD(int p0, Vector3 p1, Vector3 p2, float p3, BOOL p4, BOOL p5, BOOL p6, BOOL p7, int p8);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **p8**:

## Return value

## Research
```json
{
 "rva": "0x03C16E50",
 "calls": 92,
 "arg_cells": 11,
 "return_cells": 1,
 "evidence": "11 cells -> handle: (asset name, pos, rot, scale, xAxis, yAxis, zAxis, unused) like GTA V START_PARTICLE_FX_LOOPED_AT_COORD; result used with SET_PARTICLE_FX_LOOPED_EVOLUTION/DOES_PARTICLE_FX_LOOPED_EXIST; bracket START_PETROL_TRAIL_DECALS..START_SCRIPT_FIRE rules out START_PARTICLE_ (the petrol anchor is a genuine decal call), so PTFX is the guessed word"
}
```
