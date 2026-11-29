---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _ADD_POSTFX_VOLUME

```c
// 0x992FCF3F04AF2EBD
void _ADD_POSTFX_VOLUME(int p0, int p1, Vector3 p2, Vector3 p3, Vector3 p4, float p5, float p6, float p7, BOOL p8);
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
 "estimate": "GRAPHICS::_ADD_POSTFX_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (type 1..6, id, vec, vec, vec, float, float, float, BOOL) -> 143c23310 -> 1425d45f0/1425d4320 on DAT_149aae570: fills one of 8 0x50-byte entries (positions, scale, three floats, id, BOOL); meditationminigame calls it with (2, id, pos, Global_E0, (1,1,5), -0.2, 1.0, 0.1, 1) when animpostfx 0x0E9531A5 plays, then 0xBA6669384FF81113(0x0E9531A5, 2, id); block unordered"
}
```
