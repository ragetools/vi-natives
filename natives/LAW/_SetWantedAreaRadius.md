---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_WANTED_AREA_RADIUS

```c
// 0x058300C864B3A9B4
void _SET_WANTED_AREA_RADIUS(int p0, float p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03E91AA0",
 "calls": 27,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_SET_WANTED_AREA_RADIUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incident id, float, force): FUN_143e95500 resolves the incident; unless force, returns when vfunc +0x88 is true; if +0x2b58 == 1 stores the float at +0xacd8; scripts pass -1.0 (reset), 8, 20, 25; the radius reading rests on the values; after 0xFF6F"
}
```
