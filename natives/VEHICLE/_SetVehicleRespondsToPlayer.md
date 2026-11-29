---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_RESPONDS_TO_PLAYER

```c
// 0xDB92BB9C153F1B6B
void _SET_VEHICLE_RESPONDS_TO_PLAYER(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04508FB0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_RESPONDS_TO_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle CVehicle, bool) -> FUN_143d58860 (disassembly): component FUN_14034b9a0(+0x9c) byte +0x4a9 bit 5 = !bool, and FUN_1457e0990(+0x9c) byte +3 = !bool; scripts always pass 0 beside SET_VEHICLE_LIGHTS, SET_VEHICLE_INFLUENCES_WANTED_LEVEL and door locks; effect of the bits unknown; sorts between 0xB38E458478468B1A and 0x6A9862855B3B2CB4 (both low SET_VEHICLE_R/S)"
}
```
