---
ns: ANIMSCRIPT
confidence: rage.tools exe-behaviour
---
## _ANIMSCRIPT_IS_PED_MALE

```c
// 0x73E518F7444ED924
BOOL _ANIMSCRIPT_IS_PED_MALE(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03182920",
 "calls": 19,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Ped slot 0x12 component (0x144e59150) byte +0x2b bit 3, the same read as IS_PED_MALE (0x8B7745B99260A055, impl 0x142144bf0) with a null check; script picks between two AnimScript data sets with it. Name IS_PED_MALE itself is taken in GTA VI's table"
}
```
