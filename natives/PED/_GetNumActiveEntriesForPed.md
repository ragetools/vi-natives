---
ns: PED
confidence: rage.tools estimate low
---
## _GET_NUM_ACTIVE_ENTRIES_FOR_PED

```c
// 0x480901571F47CE59
unsigned int _GET_NUM_ACTIVE_ENTRIES_FOR_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A84B90",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_NUM_ACTIVE_ENTRIES_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> int: 14253d830 lists the ped records and counts those whose +0x110 equals DAT_14abbef44-1 (last frame); pair of 0x44A2FA4AF7437839; noun open"
}
```
