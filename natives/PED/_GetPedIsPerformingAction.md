---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_IS_PERFORMING_ACTION

```c
// 0xCA018921C3D2107A
BOOL _GET_PED_IS_PERFORMING_ACTION(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCCFC0",
 "calls": 18,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_IS_PERFORMING_ACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> bool through FUN_145876ea0 (component FUN_145876f60 +0x58/+0x10 lookups); scripts pair it with GET_PED_IS_DOING_COMBAT_ROLL on two peds in billionairefun; meaning unread"
}
```
