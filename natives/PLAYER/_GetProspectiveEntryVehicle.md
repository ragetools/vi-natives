---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_PROSPECTIVE_ENTRY_VEHICLE

```c
// 0x3F087225A764EE54
Entity _GET_PROSPECTIVE_ENTRY_VEHICLE(BOOL p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCE3E0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "PLAYER::_GET_PROSPECTIVE_ENTRY_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "From the local player ped runs FUN_145282ce0(ped, a, ~b&a, 0), a vehicle search plus LOS probe from the player position, and returns the entity; every call passes (1,1) and feeds GET_DRIVER_OF_VEHICLE."
}
```
