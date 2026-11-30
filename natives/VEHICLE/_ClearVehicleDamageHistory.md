---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_VEHICLE_DAMAGE_HISTORY

```c
// 0xCF82A1E0E40A9013
void _CLEAR_VEHICLE_DAMAGE_HISTORY(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x02B78AE0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "damage component 0x15 (created on demand): frees every 0x1830-byte record in the list +0xfc/+0x100 and zeroes the count; script calls it beside SET_VEHICLE_STRONG and CLEAR_ENTITY_LAST_DAMAGE_ENTITY | blind second reading: _CLEAR_VEHICLE_PENDING_DAMAGE"
}
```
