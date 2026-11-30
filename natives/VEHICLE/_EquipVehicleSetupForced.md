---
ns: VEHICLE
aliases: ["_EQUIP_VEHICLE_SETUP_ADDITIVE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _EQUIP_VEHICLE_SETUP_FORCED

```c
// 0x0BD67FB8D7739376
BOOL _EQUIP_VEHICLE_SETUP_FORCED(Vehicle p0, int setupId, int bakedSetup, BOOL p3);
```

## Parameters
* **p0**:
* **setupId**:
* **bakedSetup**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04A814A0",
 "calls": 7,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "Finds setupId in the vehicle setup list DAT_14a4b9c30 and applies it (1457dfe60) without the availability check, then releases the baked setup (made by 0x07F708582FFBA237) in DAT_14a4a03c8; returns 1 once the vehicle resolves. | third blind reading agrees: _EQUIP_VEHICLE_ITEM_FORCED"
}
```
