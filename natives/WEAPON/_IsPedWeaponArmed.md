---
ns: WEAPON
confidence: rage.tools estimate low
---
## _IS_PED_WEAPON_ARMED

```c
// 0x9F0E5AAAC37EC2B4
BOOL _IS_PED_WEAPON_ARMED(Entity p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044C0AF0",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "WEAPON::_IS_PED_WEAPON_ARMED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f3ef0(ped, bool, bool): weapon component FUN_14520f7a0 +0x10 bit 0; the first bool also requires bit 15 clear, the second +0x370 bit 2 clear; sorts between 0xB8E5 and 0x3F6D; bit meaning guessed"
}
```
