---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_HUNTER_ITEM_SOLD

```c
// 0x64582A4F8B3D4155
void _STAT_HUNTER_ITEM_SOLD(int p0, Entity p1, Any p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04463BA0",
 "calls": 2,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "STATS::_STAT_HUNTER_ITEM_SOLD",
 "estimate_confidence": "low",
 "estimate_evidence": "Maps item hash through 14332b970, resolves the ped's character id (+0x21c, default 0xD1164ED2) and posts via 143334dc0; only caller huntercontact passes item hash, contact ped f_2E8 and int64 amount when items are sold."
}
```
