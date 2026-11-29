---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _GET_PED_FALL_HEIGHT_THRESHOLD

```c
// 0xB91B80B6976DC1F1
float _GET_PED_FALL_HEIGHT_THRESHOLD(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCC5C0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> float: min(FUN_142965d50(0) default, comp FUN_144da6540 +0xcb0); scripts compare GET_ENTITY_HEIGHT_ABOVE_GROUND >= it together with IS_PED_FALLING; sorts after _GET_PED_DRUNK_LEVEL"
}
```
