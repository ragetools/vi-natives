---
ns: PATH
aliases: ["_INIT_SUB_PARAMS_WITH_DEFAULTS"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _INIT_SCRIPTED_GPS_ROUTE_SETTINGS

```c
// 0x516368F76EA0F2D6
void _INIT_SCRIPTED_GPS_ROUTE_SETTINGS(Any* routeSettings);
```

## Parameters
* **routeSettings**:

## Research
```json
{
 "rva": "0x03C0D5A0",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Copies engine defaults (142a7cff0, shared with _START_SCRIPTED_GPS_ROUTE) into the struct's flag bytes. Scripts call it on a zeroed nested struct, set f_8 (2/4) and store it at f_28 of the params passed to PATH._START_SCRIPTED_GPS_ROUTE. | adjudicated (A)"
}
```
