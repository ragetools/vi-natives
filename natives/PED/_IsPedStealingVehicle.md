---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_STEALING_VEHICLE

```c
// 0xBE80DABA3149E5B4
BOOL _IS_PED_STEALING_VEHICLE(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF63C0",
 "calls": 23,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_STEALING_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 145e8fbf0: (ped, vehicle) ped has the vehicle-entry component, vehicle has seats (1414a1c90), ped entering this vehicle and not in it, 144fc0db0 (driver is another ped/player, flag +0x41c bit 3); used with HAS_ENTITY_BEEN_DAMAGED_BY_ENTITY in a crime reaction; pair of EA1A (ANY < V)"
}
```
