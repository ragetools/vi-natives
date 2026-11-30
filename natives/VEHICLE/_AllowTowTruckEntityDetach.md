---
ns: VEHICLE
aliases: ["_ALLOW_VEHICLE_ATTACHMENT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ALLOW_TOW_TRUCK_ENTITY_DETACH

```c
// 0x11ECF43F24F334C0
void _ALLOW_TOW_TRUCK_ENTITY_DETACH(Vehicle towTruck, BOOL toggle);
```

## Parameters
* **towTruck**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A7E8F0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, bool): if _VEHICLE_IS_TOW_TRUCK, writes !bool to byte +0x123 of the tow arm (+0xd8 of component 144e4f2e0); scripts call it with 0 right after _ATTACH_ENTITY_TO_TOW_TRUCK and next to SET_VEHICLE_DISABLE_TOWING; flag meaning guessed | third blind reading agrees: _ALLOW_TOW_TRUCK_DETACH"
}
```
