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
 "estimate_evidence": "confidence:low: (weaponHash)->bool: 14213ba20 = info+0x362 bit 0x20, the bit 0xFE84 and 0xD1DA require clear; scripts list it with binoculars/0x6B75 as non-weapons; bracket (265C,DC35)"
}
```
