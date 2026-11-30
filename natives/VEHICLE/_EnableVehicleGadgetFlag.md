---
ns: VEHICLE
aliases: ["_ENABLE_VEHICLE_TURRET"]
confidence: rage.tools exe-ghidra-consensus
---
## _ENABLE_VEHICLE_GADGET_FLAG

```c
// 0x5EACBDEB0F91A9D4
void _ENABLE_VEHICLE_GADGET_FLAG(Vehicle p0, int flag, BOOL toggle);
```

## Parameters
* **p0**:
* **flag**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A813E0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Walks the vehicle gadget list (component shared with LOWER_FORKLIFT_FORKS, ATTACH_CONTAINER_TO_HANDLER_FRAME, IS_ANY_PED_RAPPELLING_FROM_HELI) and on gadgets of type 3 sets/clears bit flag of +0xb0; called with flags 1 and 2 after _SET_PICKUP_ROPE_LENGTH_FOR_VEHICLE. | blind second reading: _ENABLE_VEHICLE_ROPE_FLAG"
}
```
