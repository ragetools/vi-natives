---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _HAS_PED_ROBBERY_SITE_ROLE_FLAG_ANY_SITE

```c
// 0x6935E212F470F8EE
BOOL _HAS_PED_ROBBERY_SITE_ROLE_FLAG_ANY_SITE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04469730",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_HAS_PED_ROBBERY_SITE_ROLE_FLAG_ANY_SITE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, flag mask) -> bool; 142e00840 loops every loaded robbery site DAT_14ab767f0, finds the ped in the site entity list (+0xf0/+0xf8, 1406e5ea0) and tests entry +0x18 & mask; sorts after _HAS_PED_ROBBERY_SITE_FLAG (the per-site variant at 0x44696a0)"
}
```
