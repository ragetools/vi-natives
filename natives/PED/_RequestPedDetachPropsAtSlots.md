---
ns: PED
confidence: rage.tools estimate low
---
## _REQUEST_PED_DETACH_PROPS_AT_SLOTS

```c
// 0xD3DC4A2C27EBE4E7
void _REQUEST_PED_DETACH_PROPS_AT_SLOTS(Entity p0, Any* p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C11A30",
 "calls": 10,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_REQUEST_PED_DETACH_PROPS_AT_SLOTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, hash array, bool): same body as 4C1B but the objects come from the attach slots named in the array (140545750 slot lookup); between 4C1B and 7564"
}
```
