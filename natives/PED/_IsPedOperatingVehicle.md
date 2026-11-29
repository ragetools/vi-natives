---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_OPERATING_VEHICLE

```c
// 0xEC62D94C3159124C
BOOL _IS_PED_OPERATING_VEHICLE(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF5D00",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_OPERATING_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, vehicle) -> bool: vehicle passes FUN_1414a1c90, has component 0x12 (FUN_1450572a0) with flag 0x8 and archetype flag 0xE8D5B353 (FUN_140603290), and its seat-0 occupant (FUN_144eb3750) is the ped; carjacking scripts bail when true; hashes unresolved; run after IS_PED_ON_VEHICLE"
}
```
