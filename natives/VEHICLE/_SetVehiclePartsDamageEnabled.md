---
ns: VEHICLE
aliases: ["_SET_VEHICLE_CAN_BREAK_PARTS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_VEHICLE_PARTS_DAMAGE_ENABLED

```c
// 0x5F3B5E8B3A87F93A
void _SET_VEHICLE_PARTS_DAMAGE_ENABLED(Vehicle p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x02B79320",
 "calls": 32,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Ensures the damage record exists and sets bit 0 of flags (+0x2b0) to the inverse of toggle; getter is 0xAB22. Script sets it true before looping over parts to damage them. | third blind reading agrees: _SET_VEHICLE_PART_DAMAGE_ENABLED"
}
```
