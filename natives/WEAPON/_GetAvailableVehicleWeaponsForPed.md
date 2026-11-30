---
ns: WEAPON
aliases: ["_GET_ATTACHED_VEHICLE_WEAPONS"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_AVAILABLE_VEHICLE_WEAPONS_FOR_PED

```c
// 0x7F0389929C8724FE
BOOL _GET_AVAILABLE_VEHICLE_WEAPONS_FOR_PED(Vehicle p0, Ped p1, Any* outWeapons);
```

## Parameters
* **p0**:
* **p1**:
* **outWeapons**:

## Return value

## Research
```json
{
 "rva": "0x04A81E70",
 "calls": 3,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "Finds the ped's seat in the vehicle (144eb3780 component), checks the seat controls weapons, then lists the vehicle weapons component's (shared with SET_VEHICLE_WEAPON_AIM_AT_COORD) weapons for that seat into the out array; scripts call it after DOES_VEHICLE_HAVE_WEAPONS.",
 "estimate": "WEAPON::_GET_ATTACHED_VEHICLE_WEAPONS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, ped, &int[] out) -> bool: needs component 144eb3780, the ped's seat or weapon state (1450e1d80, 1414e1ee0) and the vehicle weapons component 0x30031 (14518cf10), then fills a script array; callers gate it on DOES_VEHICLE_HAVE_WEAPONS (0x73EC) and test the hashes for specific weapons; bracket 0x0333..0xF15B"
}
```
