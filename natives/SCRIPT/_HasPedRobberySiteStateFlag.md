---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _HAS_PED_ROBBERY_SITE_STATE_FLAG

```c
// 0xAE5032B6D67DF055
BOOL _HAS_PED_ROBBERY_SITE_STATE_FLAG(Ped p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044697B0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "SCRIPT::_HAS_PED_ROBBERY_SITE_STATE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "1420f2ea0 binary-searches DAT_14ab76980 for the site and looks the ped up in its entity list (1406e5ea0, shared with _HAS_PED_ROBBERY_SITE_FLAG); called for the player and the partner ped with hash 0x11F8025E"
}
```
