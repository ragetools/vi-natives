---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _GET_PED_HEALTH_STATE

```c
// 0x7B4746AD264EF619
unsigned int _GET_PED_HEALTH_STATE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCCC30",
 "calls": 206,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "returns per-entity state byte DAT_147c331d8[index] (FUN_144e23950), 6 when the ped is null; 6 also set at creation for corpses (FUN_140b4aad0) and treated as terminal by FUN_140673070; scripts test ==0/1/2 and (x-5)>1; 0x8056C6514B649B62 tests ==3"
}
```
