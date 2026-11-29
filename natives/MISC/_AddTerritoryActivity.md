---
ns: MISC
confidence: rage.tools estimate low
---
## _ADD_TERRITORY_ACTIVITY

```c
// 0x581750061E0C2116
void _ADD_TERRITORY_ACTIVITY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C050F0",
 "calls": 26,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_ADD_TERRITORY_ACTIVITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, item hash): thunk 142afb6c0 checks the item is in the compound definition list (+0xb0, stride 0x24, 142afbb40) and inserts it into the compound active map (+0x80/+0x88, 0xd0 entries); first of the compound run at 0x3c050a0 (MAPS: TERRITORY fits); bracket ADD_SHOCKING_EVENT_FOR_ENTITY..ADD_VEG_MODIFIER_SPHERE"
}
```
