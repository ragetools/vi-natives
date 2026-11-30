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
 "estimate_evidence": "Weapon item tag word +0x7c bit 9; tested with 0xDC35 (class 3), with 0x62B3/_IS_WEAPON_LAUNCHER as one class, and 'gun || launcher || this' as a threat."
}
```
