---
ns: VEHICLE
aliases: ["GET_VEHICLE_NUM_OF_BROKEN_OFF_PARTS"]
confidence: rage.tools estimate low
---
## _GET_VEHICLE_NUM_DAMAGED_PARTS

```c
// 0x0C94A506AA60A6C2
int _GET_VEHICLE_NUM_DAMAGED_PARTS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A97CD0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_NUM_DAMAGED_PARTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> int: 144a97d30: component 144e25990, short +0x34 of (+0x18)->+0x1a8 minus 145376d30((+0x18)->+0x170); scripts treat > 0 as damaged, beside HAS_ENTITY_BEEN_DAMAGED_BY_ENTITY and a health < 100 test; what is counted is a guess",
 "scripthook_vi_guess": "GET_VEHICLE_NUM_OF_BROKEN_OFF_PARTS",
 "scripthook_vi_confidence": "inferred-medium"
}
```
