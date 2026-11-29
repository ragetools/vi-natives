---
ns: WEAPON
confidence: rage.tools estimate low
---
## _IS_WEAPON_TASER

```c
// 0xDC355DE13BB7DFB8
BOOL _IS_WEAPON_TASER(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8B970",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "WEAPON::_IS_WEAPON_TASER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (weaponHash)->bool: 144aa6620 = info+0x20 == 0xF591E1D5 (one weapon type, hash not resolved by joaat of stungun/taser variants); grouped with LAUNCHER/0x265C; bracket (C76F,THROWABLE)"
}
```
