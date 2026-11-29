---
ns: PATH
confidence: rage.tools exe-behaviour-medium
---
## _ADD_NAVMESH_BLOCKING_AREA

```c
// 0xDE33FBD1D032C36C
BOOL _ADD_NAVMESH_BLOCKING_AREA(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC6270",
 "calls": 66,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(script area id, flags) -> bool: FUN_144bef8a0: area by id FUN_1413975d0, get-or-create extension 0x6c, flag bytes from flags with the same default as _ADD_NAVMESH_BLOCKING_VOLUME (flags|7 unless flags&0x20017); area ids come from 0x2C024B662D58A645; last handler before ADD_NAVMESH_BLOCKING_OBJECT"
}
```
