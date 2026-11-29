---
ns: TASK
confidence: rage.tools estimate low
---
## _ASSISTED_MOVEMENT_SET_SPEED_SCALE

```c
// 0x99B14885FE70BBDB
void _ASSISTED_MOVEMENT_SET_SPEED_SCALE(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FCAA0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "TASK::_ASSISTED_MOVEMENT_SET_SPEED_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float): same controller, FUN_142784360 stores the value clamped to [0, max] at +0x11B8, the field 0x4384 zeroes; scripts pass 1.0 / 0 next to _ASSISTED_MOVEMENT_SET_STRENGTH(1.0,1.0)/(0,0); noun guessed, sorts between RESET_STRENGTH and SET_STRENGTH"
}
```
