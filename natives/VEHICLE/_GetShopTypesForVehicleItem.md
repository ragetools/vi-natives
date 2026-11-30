---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_SHOP_TYPES_FOR_VEHICLE_ITEM

```c
// 0xE9DBC6AEE3CA9477
void _GET_SHOP_TYPES_FOR_VEHICLE_ITEM(int vehicleItem, Any* outTypes);
```

## Parameters
* **vehicleItem**:
* **outTypes**:

## Research
```json
{
 "rva": "0x04A85D10",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Vehicle item table DAT_14a922f20, info +0xb8 44-bit set copied as indices into array; callers pass it with entity coords to a find-nearest helper, empty list -> 'not available' text. Twin of EDF4. | third blind reading agrees: _GET_SHOP_TYPES_FOR_VEHICLE_SETUP"
}
```
