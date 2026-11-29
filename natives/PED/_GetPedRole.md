---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_ROLE

```c
// 0xD2089D29DD0ED348
unsigned int _GET_PED_ROLE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCD700",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_ROLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> component slot 0x3b (FUN_144ef6110, the one holding the relationship group hash at +0x128) field +0x168 u32, default from a sorted global table (FUN_141c0d950); scripts pass it straight to 0x5342057DE5A227FD(ped, value) in a decorator state machine; noun is the earlier estimate"
}
```
