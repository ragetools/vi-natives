---
ns: WEAPON
confidence: rage.tools estimate low
---
## _IS_WEAPON_SUBLETHAL

```c
// 0xC76FC0DF746C020C
BOOL _IS_WEAPON_SUBLETHAL(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8B910",
 "calls": 38,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "WEAPON::_IS_WEAPON_SUBLETHAL",
 "estimate_confidence": "low",
 "estimate_evidence": "Weapon info lookup (shared with IS_WEAPON_MELEE_WEAPON/_IS_WEAPON_LAUNCHER) returns info+0x362 bit 0x20; scripts test it beside knife/throwable checks and return !this, treating flagged weapons as non-harmful; exact noun guessed."
}
```
