---
ns: GRAPHICS
aliases: ["_ADD_POSTFX_VOLUME"]
confidence: rage.tools estimate low
---
## _SET_VOLUMETRIC_POSTFX_PARAMS

```c
// 0x992FCF3F04AF2EBD
void _SET_VOLUMETRIC_POSTFX_PARAMS(int p0, int p1, Vector3 p2, Vector3 p3, Vector3 p4, float p5, float p6, float p7, BOOL p8);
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

## Research
```json
{
 "rva": "0x03C16A10",
 "calls": 1,
 "arg_cells": 12,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_VOLUMETRIC_POSTFX_PARAMS",
 "estimate_confidence": "low",
 "estimate_evidence": "143c23310: type 1..6 fills an entry of the graphics manager DAT_149aae570 (1425d45f0/1425d4320) with three vectors, three floats, id and BOOL; meditationminigame calls it once an animpostfx stackhash plays, then 0xBA66(stackhash,2,id)"
}
```
