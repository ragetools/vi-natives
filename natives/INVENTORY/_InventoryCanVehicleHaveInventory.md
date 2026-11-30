---
ns: INVENTORY
aliases: ["_INVENTORY_ALLOCATE_FOR_VEHICLE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _INVENTORY_CAN_VEHICLE_HAVE_INVENTORY

```c
// 0x3BA6786D32DAC86E
BOOL _INVENTORY_CAN_VEHICLE_HAVE_INVENTORY(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E89390",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Same component test as 0x35495A6A on a vehicle; called only when _INVENTORY_GET_INVENTORY_ID_FROM_VEHICLE returned -1, and the script bails out when false. | third blind reading agrees: _INVENTORY_CAN_VEHICLE_HAVE_INVENTORY"
}
```
