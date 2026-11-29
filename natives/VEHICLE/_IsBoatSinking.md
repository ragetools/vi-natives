---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_BOAT_SINKING

```c
// 0x6CD4873A6CEDFAC5
BOOL _IS_BOAT_SINKING(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A88AD0",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_BOAT_SINKING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: boat component 144f80af0 float +0x5b4 > 0.5; scripts start a 15 s timer while a driveable boat is not in this state and act (explode, flip) when it is; sorts after _IS_BOAT_GROUNDED"
}
```
