---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_SPOT_LIGHT_OUTER_CONE_ANGLE

```c
// 0x7F915646B0FA53CA
void _SET_SPOT_LIGHT_OUTER_CONE_ANGLE(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04508C10",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_SPOT_LIGHT_OUTER_CONE_ANGLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (index, float rad) -> FUN_14450fc00: light record +0x64 = value*57.2958, +0x80 = 1; mode 1 passes 1.0472 (60 degrees) right after 0x58ED's 30 degrees"
}
```
