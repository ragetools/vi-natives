---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_POSITIONED_LIGHT_MIN_PITCH

```c
// 0x83F2E001054E1B01
void _SET_POSITIONED_LIGHT_MIN_PITCH(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045087C0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_POSITIONED_LIGHT_MIN_PITCH",
 "estimate_confidence": "low",
 "estimate_evidence": "light record +0x70 = radians*57.2958, dirty +0x81; set with 0xDCB6 from one slider (0 in mode 3)"
}
```
