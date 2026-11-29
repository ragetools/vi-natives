---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_SUSPICION_LEVEL_OF_PED

```c
// 0x54EB353FB695866D
float _GET_SUSPICION_LEVEL_OF_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x045020C0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_SUSPICION_LEVEL_OF_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> float: FUN_144516250 resolves the ped (class 0x94821659 CPed) and FUN_1440f85f0(ped, 1) reads the local player component +0x10e0 value for that ped (FUN_1440f8670) when the ped is type 3; scripts compare it with 1.0 for two looked-up peds"
}
```
