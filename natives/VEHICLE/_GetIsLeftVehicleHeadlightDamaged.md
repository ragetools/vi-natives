---
ns: VEHICLE
aliases: ["_GET_IS_FRONT_BUMPER_DAMAGED"]
confidence: rage.tools exe-ghidra-consensus
---
## _GET_IS_LEFT_VEHICLE_HEADLIGHT_DAMAGED

```c
// 0x91C3DD274DB23C2B
BOOL _GET_IS_LEFT_VEHICLE_HEADLIGHT_DAMAGED(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A838A0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Vehicle damage component: finds the part (type 0x6897F5C3) on the bone in model-info short +0x106 and tests its damage ratio; twin 0xBC956B2B reads +0x108. Scripts OR both with IS_VEHICLE_DOOR_DAMAGED. Official pair fits order L<R. | blind second reading: GET_IS_LEFT_VEHICLE_HEADLIGHT_DAMAGED"
}
```
