---
ns: PED
confidence: rage.tools estimate low
---
## _REMOVE_ALWAYS_UPDATE_PED

```c
// 0xEA9F883BDDE03F25
BOOL _REMOVE_ALWAYS_UPDATE_PED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C10A90",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_REMOVE_ALWAYS_UPDATE_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves ped, removes its pool handle from the global list 0x147b942c0 (count 0x147b942bc) by memmove and returns whether it was there; scripts call it on mission peds at cleanup."
}
```
