---
ns: PED
aliases: ["_HAS_PED_EMOTIONAL_PRESET_LOADED"]
confidence: rage.tools exe-behaviour-medium
---
## _HAS_EMOTIONAL_PRESET_LOADED

```c
// 0xD96A260621C6FB4D
BOOL _HAS_EMOTIONAL_PRESET_LOADED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCEDA0",
 "calls": 21,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, preset hash): FUN_144be5450 resolves the preset (FUN_1419e6220) against the ped's move component +0x2128, FUN_144be89a0 checks the streamed asset (type 0x25) is loaded; called after _REQUEST_PED_EMOTIONAL_PRESET; PED_ cannot sort before HAS_MOTION_TYPE_ASSET_LOADED"
}
```
