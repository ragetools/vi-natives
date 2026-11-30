---
ns: TASK
aliases: ["_GET_SCENARIO_POINT_TYPE_PED_IS_USING"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_SCENARIO_TYPE_OF_POINT_PED_IS_USING

```c
// 0xAA78625DD2FA8E44
int _GET_SCENARIO_TYPE_OF_POINT_PED_IS_USING(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445F1E0",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(ped) -> type hash: 144483250 takes the ped's scenario task, its type index (144feb630), and returns the type info's first field (default 0x6C8555B7); scripts switch on dps_lean_* hashes. POINT_TYPE_.. sorts before GET_SCENARIO_POINTS_IN_AREA, so it breaks the window."
}
```
