---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_MODEL_WEAPON_COMPONENTS

```c
// 0xEA6BBD45D8A1E164
BOOL _GET_MODEL_WEAPON_COMPONENTS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A847F0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "WEAPON::_GET_MODEL_WEAPON_COMPONENTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (weapon item key, &int[]) -> bool: table DAT_14a922f88, 145220bc0 builds the item component list and copies its hashes into the script array; used by 0x27D6B757C9F687D8 for the default components"
}
```
