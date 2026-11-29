---
ns: PED
confidence: rage.tools estimate low
---
## _GET_DAMAGE_TYPE_FLAG

```c
// 0xF2068B9D18FB0D3D
BOOL _GET_DAMAGE_TYPE_FLAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCAB30",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_GET_DAMAGE_TYPE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, type) -> bool: same table, FUN_143ba4460 returns bit 2 of +0xe8+type*0xc (the bit 0xBB571B3FB0D89FC1 sets); bit meaning unknown"
}
```
