---
ns: VEHICLE
aliases: ["SET_NEXT_DESIRED_MOVE_STATE", "_SET_OIL_LEVEL"]
confidence: rage.tools estimate low
---
## _SET_NITROUS_LEVEL

```c
// 0xF8608BD96BB7A1E7
void _SET_NITROUS_LEVEL(Vehicle p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A907B0",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_NITROUS_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, float) -> component 0x12 (shared with _GET_VEHICLE_PETROL_CAPACITY_AND_LEVEL) +0xa4 = f * capacity +0xa8; scripts pass 1.0 right after SET_VEHICLE_ENGINE_ON; which fluid is a guess",
 "scripthook_vi_guess": "SET_NEXT_DESIRED_MOVE_STATE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
