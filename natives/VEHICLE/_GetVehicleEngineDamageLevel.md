---
ns: VEHICLE
aliases: ["_GET_VEHICLE_DAMAGE_RATIO"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_VEHICLE_ENGINE_DAMAGE_LEVEL

```c
// 0xC26C7E69CF94CBB1
float _GET_VEHICLE_ENGINE_DAMAGE_LEVEL(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x02B78D50",
 "calls": 133,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Reads float at +0x70 of the vehicle damage record, 0 if none (133 call sites). Compared to 0.25-0.8; one script applies damage to the 'engine' part group when it exceeds a limit, and turns toggle 0x763A off above 0.8. | third blind reading agrees: _GET_VEHICLE_ENGINE_DAMAGE"
}
```
