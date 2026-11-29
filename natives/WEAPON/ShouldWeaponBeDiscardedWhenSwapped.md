---
ns: WEAPON
confidence: rage.tools estimate low
---
## SHOULD_WEAPON_BE_DISCARDED_WHEN_SWAPPED

```c
// 0x9AC287AEF48E7994
BOOL SHOULD_WEAPON_BE_DISCARDED_WHEN_SWAPPED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A955C0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "WEAPON::SHOULD_WEAPON_BE_DISCARDED_WHEN_SWAPPED",
 "estimate_confidence": "low",
 "estimate_evidence": "demoted 2026-11-29: the handler tests weapon info flag bit 0x4a, which the GTA VI parser schema names NoAmmoDisplay; DiscardWhenSwapped is bit 0x32"
}
```
