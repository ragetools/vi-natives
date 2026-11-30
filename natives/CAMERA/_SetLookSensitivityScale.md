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
 "estimate_evidence": "clamps to (0,3] (1.0 when <= 0) and 0x1441fa000 stores it at +0x334 of 0x1457910d0(); clublaunchparty sets 2.5 then resets 1.0 after removing an input layer. Subject guessed."
}
```
