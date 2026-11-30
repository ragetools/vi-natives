---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_FORCED_EVENT_PED

```c
// 0x67680E44A9AF860E
void _CLEAR_FORCED_EVENT_PED(int p0, Ped p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0445C790",
 "calls": 13,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_FORCED_EVENT_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "if ped resolves, 144487e40 builds a command (vtable 146622fc0, ped pool handle) and passes it to 142deebf0 for the hash-keyed record in the 142de module; scripts pass a hash and persistent-character/player peds at cleanup"
}
```
