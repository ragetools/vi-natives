---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _GET_MAX_AMMO_IN_CLIP_WITH_COMPONENTS

```c
// 0xFE41ADD8B7FECF66
int _GET_MAX_AMMO_IN_CLIP_WITH_COMPONENTS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A84220",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(weapon hash, int[] components) -> int: weapon info by hash (140081790), 1407bf270, applies each component hash of the array (1404bf860 + 141019110), then 14120df80 and the clip routine 140bff460; last before GET_MAX_AMMO_IN_CLIP"
}
```
