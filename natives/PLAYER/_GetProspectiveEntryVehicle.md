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
 "estimate_evidence": "confidence:low: (bool, bool) -> FUN_145282ce0(local player ped, a, ~b & a, 0), a probe from the player position, returned as a handle; every call passes (1,1) and feeds GET_DRIVER_OF_VEHICLE or a vehicle classifier, so it is a vehicle near the player; sorts before GET_RELATIONSHIP_BETWEEN_PEDS"
}
```
