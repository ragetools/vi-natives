---
ns: PED
confidence: rage.tools estimate low
---
## _ADD_ALWAYS_TRACKED_PED

```c
// 0xCBB3608EE82081CE
BOOL _ADD_ALWAYS_TRACKED_PED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C04290",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_ADD_ALWAYS_TRACKED_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "Appends the ped pool handle to the global growable list DAT_147b942c0 if absent; returns false if already listed. Called on spawned cops and race drivers after setup. Not ADD_BLIP_FOR_ENTITY: no blip, returns bool."
}
```
