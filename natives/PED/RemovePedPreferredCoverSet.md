---
ns: PED
confidence: rage.tools exe-behaviour+list-medium
---
## REMOVE_PED_PREFERRED_COVER_SET

```c
// 0x6210BAEAC5E57E0E
void REMOVE_PED_PREFERRED_COVER_SET(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD44D0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(ped) -> stub: resolves the CPed and does nothing; GTA V REMOVE_PED_PREFERRED_COVER_SET(Ped) is 2 cells and the only untaken list name in REMOVE_PED_FROM_MOUNT..REMOVE_PED_STAY_OUT_AREA (REMOVE_PED_HELMET takes 3 cells); clubtowerblock calls it once on cleanup"
}
```
