---
ns: VEHICLE
aliases: ["_IS_JETSKI_IN_WATER"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _IS_LANDING_GEAR_INTACT

```c
// 0xB3E191FB51F0E95F
BOOL _IS_LANDING_GEAR_INTACT(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A88FB0",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Gets the landing-gear component (helper shared only with GET_LANDING_GEAR_STATE); true only if every gear element (+0x14 count) passes its vfunc +0x50 check. Callers treat 0 as wreck beside ARE_PLANE_CONTROL_PANELS_INTACT. | adjudicated (B)"
}
```
