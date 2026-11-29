---
ns: MISC
confidence: rage.tools estimate low
---
## _CHECK_MISSION_INVENTORY_ACTIVE

```c
// 0xF67692D39CA33C5A
BOOL _CHECK_MISSION_INVENTORY_ACTIVE(BOOL p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E82E60",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_CHECK_MISSION_INVENTORY_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> bool: 0x143eb8870 reads state bytes +0x77a3/+0x7794 of manager 0x14a922bd8 under its lock +0x77a8, true first refreshing it (0x143e9a5d0, 0x142edc960); follows the earlier estimate, unverified"
}
```
