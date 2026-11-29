---
ns: WEAPON
confidence: rage.tools estimate low
---
## _IS_WEAPON_NON_STANDARD

```c
// 0x62B352DAB29E44CC
BOOL _IS_WEAPON_NON_STANDARD(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8B310",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "WEAPON::_IS_WEAPON_NON_STANDARD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (weapon hash) -> tag bit 0xe6 (1450e1330); always tested together with 0x265C, _IS_WEAPON_LAUNCHER and 0xDC35 as one class; tag meaning unknown; between 0x0BBE and IS_WEAPON_ONE_HANDED"
}
```
