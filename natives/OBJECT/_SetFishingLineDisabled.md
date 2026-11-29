---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_FISHING_LINE_DISABLED

```c
// 0x778A1EDA835E6355
void _SET_FISHING_LINE_DISABLED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8F550",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_FISHING_LINE_DISABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (rod or ped, bool) -> fishing-rod extension 0xF8C4FCF4 of the weapon object: +0x28 bit 13 = bool; a cleanup calls it with 1 on two stored rods; must sort below 0x7340 and _SET_FISHING_ROD_FLAGS; meaning guessed"
}
```
