---
ns: PED
confidence: rage.tools estimate low
---
## _GET_EXTENDED_PED_CUFFED_STATE

```c
// 0x165C0B56704F11C7
BOOL _GET_EXTENDED_PED_CUFFED_STATE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCACA0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_GET_EXTENDED_PED_CUFFED_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool) -> bool: false -> bit 3 of comp FUN_144eda820 +0x10 (the bit IS_PED_CUFFED reads), true -> byte +8 of comp FUN_1450f21c0 +0x30; script: !IS_PED_CUFFED(p) || !this(p, 0); placeholder words to sort before _GET_FIRST_ENTITY_PED_IS_CARRYING"
}
```
