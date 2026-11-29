---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_ATTACHED_PROPS_AT_SLOTS

```c
// 0xFF89AC1327885E72
void _RESET_ATTACHED_PROPS_AT_SLOTS(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C11C30",
 "calls": 20,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_RESET_ATTACHED_PROPS_AT_SLOTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, hash array): same reset limited to the listed slots (task item compared with the array); between CAFC and RESET_ENTITY_ALPHA"
}
```
