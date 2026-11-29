---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_MAX_AMMO_IN_CLIP_FOR_ITEM

```c
// 0x27D6B757C9F687D8
BOOL _GET_MAX_AMMO_IN_CLIP_FOR_ITEM(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A841C0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "WEAPON::_GET_MAX_AMMO_IN_CLIP_FOR_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (item key, int* out) -> bool: item table DAT_14a922f88, takes the item weapon hash and its component list (0xEA6BBD45D8A1E164 routine 144aaf690) and calls the 0xFE41ADD8B7FECF66 routine 144ab0db0, writes the clip size"
}
```
