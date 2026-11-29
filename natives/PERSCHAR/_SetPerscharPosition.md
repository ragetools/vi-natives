---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _SET_PERSCHAR_POSITION

```c
// 0x15D53BB6A6385290
void _SET_PERSCHAR_POSITION(Entity p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDAF40",
 "calls": 47,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(perschar, vector): FUN_141843d60 resolves the perschar (FUN_140445600), takes record+0x38, checks |x|,|y|,|z| below a bound (VANDPS/VCMPLTPS), then FUN_1405798f0 and FUN_141843de0(obj, &pos, 0.0); call sites pass literal coordinates or GET_ENTITY_COORDS; sorts between SET_PERSCHAR_OUTFIT and SET_PERSCHAR_SCHEDULE"
}
```
