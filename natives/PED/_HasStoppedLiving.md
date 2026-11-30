---
ns: PED
aliases: ["_HAS_PED_ACTIVE_STATE"]
confidence: rage.tools estimate low
---
## _HAS_STOPPED_LIVING

```c
// 0xB178F8B7600A064D
BOOL _HAS_STOPPED_LIVING(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BFA80",
 "calls": 561,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_HAS_STOPPED_LIVING",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14192b180: ped record of class 0x60000 slot 0x40 (FUN_144ef6280) field +0x128 != 1; 562 call sites use it as a validity/alive-style guard (return !x(ped) in task-state methods); exact state unknown"
}
```
