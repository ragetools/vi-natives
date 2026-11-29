---
ns: VEHICLE
aliases: ["GET_VEHICLE_NUM_OF_BROKEN_LOOSEN_PARTS"]
confidence: rage.tools estimate low
---
## _WHEELS_GET_VEHICLE_TRACTION

```c
// 0x44D7211106D733B8
float _WHEELS_GET_VEHICLE_TRACTION(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A97BB0",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_WHEELS_GET_VEHICLE_TRACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> float: FUN_142b89ad0 averages over the wheels component FUN_14515d910 (wheel flags +0x1198/+0x1190, health, surface) into a 0..1 score; scripts require >=0.6 with engine health >=0.5 and treat <=0.01 as stuck; handler in the W.. tail after 0x6C78, so the name starts with W; words guessed",
 "scripthook_vi_guess": "GET_VEHICLE_NUM_OF_BROKEN_LOOSEN_PARTS",
 "scripthook_vi_confidence": "inferred-medium"
}
```
