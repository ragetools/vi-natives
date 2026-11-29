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
 "estimate_evidence": "confidence:low: (item hash, ped, int64, int) -> 14447cc30 (14447cb40, 14332b970); only caller huntercontact passes GetHashCode of the item, the contact ped p0->f_2E8 and a quantity, followed by 0xF16FCDE3 inventory code; twin of 0x0D26F145"
}
```
