---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_INVENTORY_ITEMS_OF_VEHICLE

```c
// 0x1AAE56AB524CF015
void _GET_INVENTORY_ITEMS_OF_VEHICLE(Vehicle p0, Any* outItems);
```

## Parameters
* **p0**:
* **outItems**:

## Research
```json
{
 "rva": "0x04A83780",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Resolves the vehicle, checks ECS component 0x1E (145301d10/144e68150), sizes the script array to +0x304 and pushes each item key from the +0x308 list; story scripts loop over the filled array. | third blind reading agrees: _GET_INVENTORY_ITEMS_FOR_VEHICLE"
}
```
