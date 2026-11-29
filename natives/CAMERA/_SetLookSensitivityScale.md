---
ns: CAMERA
confidence: rage.tools estimate low
---
## _SET_LOOK_SENSITIVITY_SCALE

```c
// 0xD4A6336CBA38DA2B
void _SET_LOOK_SENSITIVITY_SCALE(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD7730",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "CAMERA::_SET_LOOK_SENSITIVITY_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float): 0x143cdd810 clamps to (0,3], 1.0 when <= 0, and 0x1441fa000 stores it at +0x334 of 0x1457910d0(); scripts reset it to 1.0 right after removing an input layer (0xB02B860C01D73770) and set 2.5 in clublaunchparty; what +0x334 scales is a guess"
}
```
