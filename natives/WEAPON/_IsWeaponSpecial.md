---
ns: WEAPON
confidence: rage.tools estimate low
---
## _IS_WEAPON_SPECIAL

```c
// 0x265C17461535BA26
BOOL _IS_WEAPON_SPECIAL(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8B8B0",
 "calls": 19,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "WEAPON::_IS_WEAPON_SPECIAL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (weaponHash)->bool: tag bit 0x49; always tested together with 0x62B3, _IS_WEAPON_LAUNCHER and 0xDC35 as one class; bracket (SNIPER,THROWABLE) before C76F"
}
```
