---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _IS_PROJECTILE_TYPE_IN_SCRIPT_AREA

```c
// 0x7753CBBD1F06EB8C
BOOL _IS_PROJECTILE_TYPE_IN_SCRIPT_AREA(int p0, unsigned int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8C4B0",
 "calls": 26,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(scriptAreaId, weaponHash, BOOL byLocalPlayer) -> bool: 143e9fb80 resolves the area (144f1f810), matches projectile type through 1401a1810, owner against DAT_14ab56e38; literals are weapon hashes; between IS_PROJECTILE_TYPE_IN_AREA and IS_PROJECTILE_TYPE_WITHIN_DISTANCE"
}
```
