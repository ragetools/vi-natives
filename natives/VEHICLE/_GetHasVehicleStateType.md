---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_HAS_VEHICLE_STATE_TYPE

```c
// 0x869C1F4818C690F1
unsigned int _GET_HAS_VEHICLE_STATE_TYPE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83380",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_HAS_VEHICLE_STATE_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle -> int: vehicle component slot 0x1C (144e9dbe0) byte +0x60 & 7 (144ec3e20), 1 when no vehicle; keysmodshoptutorial compares it with 0 and 2 for the player's vehicle; same component as 0x4D649D5A69C1BD17; between _GET_HAS_PED_GOT_WEAPON and GET_HELI_MAIN_ROTOR_HEALTH"
}
```
