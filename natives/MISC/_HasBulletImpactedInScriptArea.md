---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _HAS_BULLET_IMPACTED_IN_SCRIPT_AREA

```c
// 0x7A04DDFF3F92707F
BOOL _HAS_BULLET_IMPACTED_IN_SCRIPT_AREA(int p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E88E50",
 "calls": 21,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(scriptAreaId, BOOL byLocalPlayer, BOOL p2) -> bool: area = 144f1f810(id) (script-area resolver), optional ped DAT_14ab56e38 (local player, alive check 144e52850); 14253d1e0 walks the bullet-impact table 0x147641430 (count 0x147642430, owners 0x147643450) testing area bounds and shape vfunc +0x40; HAS_BULLET_IMPACTED_IN_AREA (0x3e88dd0, the handler just before) runs the same table through 14253d09"
}
```
