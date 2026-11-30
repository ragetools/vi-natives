---
ns: VEHICLE
aliases: ["_GET_IS_REAR_BUMPER_DAMAGED"]
confidence: rage.tools exe-ghidra-consensus
---
## _GET_IS_RIGHT_VEHICLE_HEADLIGHT_DAMAGED

```c
// 0xBC956B2BF73179A5
BOOL _GET_IS_RIGHT_VEHICLE_HEADLIGHT_DAMAGED(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83900",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Identical to 0x91C3DD27 but uses model-info bone short +0x108 (second of the pair); same damage-check callers next to IS_VEHICLE_DOOR_DAMAGED; official GTA V name, follows the LEFT one in handler order. | blind second reading: GET_IS_RIGHT_VEHICLE_HEADLIGHT_DAMAGED"
}
```
