---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _GET_PERSCHAR_POSITION

```c
// 0x637CD35DA1190333
Vector3 _GET_PERSCHAR_POSITION(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCE0B0",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "perschar handle (FUN_140445600) -> Vector3: FUN_144fdea70 copies +0xd0 of the spawned ped (+0x38) else of the record (+0x40); scripts feed it to SET_ENTITY_COORDS_NO_OFFSET; COORDS cannot sort after _GET_PERSCHAR_PED_INDEX"
}
```
