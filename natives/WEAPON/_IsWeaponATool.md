---
ns: WEAPON
confidence: rage.tools estimate low
---
## _IS_WEAPON_A_TOOL

```c
// 0xB83C8C83636098C5
BOOL _IS_WEAPON_A_TOOL(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8AF50",
 "calls": 59,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "WEAPON::_IS_WEAPON_A_TOOL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (weaponHash)->bool: tag bit 0xdf of item+0x74; nearly always tested with _IS_WEAPON_BINOCULARS, 0x23E4 and unarmed 0x5595784F as 'holding no real weapon' sets; bracket (A_SHORTARM,BINOCULARS) leaves A_[T-Z]/B[A-H]"
}
```
