---
ns: VEHICLE
confidence: rage.tools exe-ghidra-medium
---
## _GET_AUTOPILOT_ACTIVE

```c
// 0xF15B520E5BC58EDA
BOOL _GET_AUTOPILOT_ACTIVE(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A81EE0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Resolves the vehicle, gets its driver AI component and, when bit 24 of +0x130 is set, returns byte +0xBC of the autopilot object (same helper as _SET_AUTOPILOT_ACTIVE). robbergetvehicle calls _SET_AUTOPILOT_ACTIVE(veh,1) only when this is false.",
 "estimate": "VEHICLE::_GET_AUTOPILOT_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: driver AI component 0x30011 (144e24670): when bit 24 of +0x130 is set returns byte +0xbc of 1456dcb60(+0x200), else 0; robbergetvehicle calls 0xBA00E44BE991C666(veh, 1) when it is false; the model's estimate, fits GET_AT..GET_BEST"
}
```
