---
ns: PED
aliases: ["_ARE_ALL_AMBIENT_PED_RESERVATIONS_READY"]
confidence: rage.tools exe-behaviour-medium
---
## _ARE_ALL_RESERVED_AMBIENT_PEDS_READY

```c
// 0x6C11AB8DA1BDF00D
BOOL _ARE_ALL_RESERVED_AMBIENT_PEDS_READY();
```

## Return value

## Research
```json
{
 "rva": "0x04BC6AD0",
 "calls": 12,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> bool: FUN_144bef520 on the current script thread (FUN_144f61e80/f30): true when +0x3b1 <= +0x3b2, or when FUN_1429d5f00(+0x3b4) says more than 2000 ms passed; +0x3b1/+0x3b2 are what _GET_NUM_RESERVED_AMBIENT_PEDS_DESIRED / _READY return; ARE_ALL_NAVMESH_REGIONS_LOADED < ARE_ALL_R < 0xAB78"
}
```
