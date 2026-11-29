---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_VEHICLE_REACHABLE_BY_PLAYER

```c
// 0xB38E458478468B1A
void _SET_VEHICLE_REACHABLE_BY_PLAYER(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04508F50",
 "calls": 96,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_VEHICLE_REACHABLE_BY_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle CVehicle, bool) -> FUN_145e539c0: true gets a component via FUN_141bae830(DAT_14ab56e30, veh), probes the vehicle position through FUN_14034cca0 and uses flag 1 only when that finds nothing; false uses FUN_144eb34d0 and flag 0; then FUN_140c8c650(comp, flag, -1, -1, 1, 0, 1); 96 calls with 1 beside SET_VEHICLE_DOORS_LOCKED; only SET_VEHICLE_* fits the bracket for a vehicle"
}
```
