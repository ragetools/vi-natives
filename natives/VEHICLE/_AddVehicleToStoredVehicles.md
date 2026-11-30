---
ns: VEHICLE
aliases: ["_ADD_VEHICLE_TO_VEHICLE_RECORDS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ADD_VEHICLE_TO_STORED_VEHICLES

```c
// 0x7C4A420DE0927E91
Hash _ADD_VEHICLE_TO_STORED_VEHICLES(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A7E700",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(vehicle) -> id: unless the vehicle belongs to the local player component or driver flag +0x19 bit 5, 14594b040(veh, 0x1ffffffff) stores a 0xE0 vehicle-state record (shared with _STORE_VEHICLE_STATE); scripts keep the id in a map; 0xECAB later reads it | third blind reading agrees: _ADD_VEHICLE_TO_STORED_STATES"
}
```
