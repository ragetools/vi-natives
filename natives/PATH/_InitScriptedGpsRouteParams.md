---
ns: PATH
aliases: ["_INIT_PARAMS_WITH_DEFAULTS"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _INIT_SCRIPTED_GPS_ROUTE_PARAMS

```c
// 0x899A7A8AEDA43CE7
void _INIT_SCRIPTED_GPS_ROUTE_PARAMS(Any* routeParams);
```

## Parameters
* **routeParams**:

## Research
```json
{
 "rva": "0x03C0D550",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Fills the struct from engine defaults (142a7cff0, shared with _START_SCRIPTED_GPS_ROUTE): +8 = 0, +0xC/+0xD, +0x10, +0x18, 0x333FC632 at +0x1C, flag bits +0x20. Called on the outer struct whose f_28 holds 0x5163's struct. | adjudicated (A)"
}
```
