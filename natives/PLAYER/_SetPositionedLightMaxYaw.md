---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_POSITIONED_LIGHT_MAX_YAW

```c
// 0xBC6DD5B70B37AD93
void _SET_POSITIONED_LIGHT_MAX_YAW(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04508770",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_POSITIONED_LIGHT_MAX_YAW",
 "estimate_confidence": "low",
 "estimate_evidence": "light record +0x6c = radians*57.2958, dirty +0x81; always set together with 0x68AB to the same value (pi/2 in mode 3)"
}
```
