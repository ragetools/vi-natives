---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ENABLE_BOAT_DAMAGE

```c
// 0xFA465116B7A4FA10
void _SET_ENABLE_BOAT_DAMAGE(Vehicle p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A8F3C0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle,bool): boat component (TASK_BOAT_MISSION-shared) +0x669 bit 0 = !bool (a disable flag); one call with 1 among damage settings (EXPLODES_ON_HIGH_EXPLOSION_DAMAGE, part parameters) on a cargo ship boat. | third blind reading agrees: _SET_ENABLE_BOAT_BUOYANCY_DAMAGE"
}
```
