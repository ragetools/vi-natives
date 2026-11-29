---
ns: VEHICLE
aliases: ["SET_NEXT_DESIRED_MOVE_STATE"]
confidence: rage.tools estimate low
---
## _SET_OIL_LEVEL

```c
// 0xF8608BD96BB7A1E7
void _SET_OIL_LEVEL(Entity p0, float p1);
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
 "estimate": "VEHICLE::_SET_OIL_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float) -> 144aa0f10: vehicle component 0x12 (1450572a0) +0xa4 = f * +0xa8 (a level as a fraction of its capacity, outside the +0xc4 entry list 0x27AF scales); always 1.0 on the player's vehicle beside SET_VEHICLE_ENGINE_ON and 0x9399B76927E69743; bracket SET_MISSION_TRAIN_COORDS..SET_PARKED_* forces SET_M..SET_PA, so \"oil\" is a guess for which level it is",
 "scripthook_vi_guess": "SET_NEXT_DESIRED_MOVE_STATE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
