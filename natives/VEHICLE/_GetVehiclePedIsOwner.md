---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_VEHICLE_PED_IS_OWNER

```c
// 0x1A7C08EC2F2AD549
BOOL _GET_VEHICLE_PED_IS_OWNER(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A86E70",
 "calls": 18,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_PED_IS_OWNER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle, CPed -> vehicle component 0x12 (1450572a0), 140603290 checks tag 0xe8d5b353 and flag masks 0x1004/0x2000 against the ped; scripts require it before treating a vehicle as usable by the player"
}
```
