---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_THIS_MODEL_A_BUS

```c
// 0x53852E42645E00E9
BOOL _IS_THIS_MODEL_A_BUS(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A89840",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_THIS_MODEL_A_BUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: model -> 14213bdb0: vehicle archetype (+0x99&7 == 5) with type +0x1dc == 0; between IS_THIS_MODEL_A_BOAT and IS_THIS_MODEL_A_CAR, class 4 in native.func_00114A with van exceptions; type 0 has no name yet (CAR checks 5, PLANE 1, QUADBIKE 2, BIKE 7..8, BICYCLE 8, BOAT 9..11, TRAIN 12..13)"
}
```
