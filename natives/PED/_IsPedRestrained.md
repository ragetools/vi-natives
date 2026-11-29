---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_RESTRAINED

```c
// 0x10D1FB2EFD7EC52E
BOOL _IS_PED_RESTRAINED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BD1730",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_RESTRAINED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool) -> component FUN_144e63d10 object FUN_1450021f0(+0x234, +0xb30) exists; with bool also object +0x30 == 2 and FUN_1412212e0(ped); earlier estimate"
}
```
