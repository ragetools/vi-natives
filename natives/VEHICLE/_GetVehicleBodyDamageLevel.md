---
ns: VEHICLE
aliases: ["_GET_VEHICLE_DEFORMATION_RATIO"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_VEHICLE_BODY_DAMAGE_LEVEL

```c
// 0xC2A9EC39C422A806
float _GET_VEHICLE_BODY_DAMAGE_LEVEL(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x02B78CE0",
 "calls": 29,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Reads float at +0x6c of the vehicle damage record, 0 if none. Scripts compare it to 0.5 to 0.9 as a vehicle-is-damaged test, together with dirt level and the two sibling levels. Body/engine/part assignment is a guess. | third blind reading agrees: _GET_VEHICLE_BODY_DAMAGE"
}
```
