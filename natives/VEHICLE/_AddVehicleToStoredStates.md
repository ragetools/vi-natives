---
ns: VEHICLE
aliases: ["_ADD_VEHICLE_TEMPLATE"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _ADD_VEHICLE_TO_STORED_STATES

```c
// 0xB06B500DCD937238
int _ADD_VEHICLE_TO_STORED_STATES(Vehicle p0, BOOL full);
```

## Parameters
* **p0**:
* **full**:

## Return value

## Research
```json
{
 "rva": "0x04A7E690",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "144abdc30 allocates a 0xE0 record, copies the vehicle's state into it (141c729d0, as _STORE_VEHICLE_STATE) with mask 0xffffffff when the bool is set (refused past 0x31 live) else 0xffffff03, gives it a fresh hashed id, appends it to list 14a4b9c30 and returns the id | adjudicated (A)"
}
```
