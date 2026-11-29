---
ns: PED
confidence: rage.tools estimate low
---
## _TRIGGER_PED_ROBBERY_RESPONSE

```c
// 0xD23A06ED14825609
void _TRIGGER_PED_ROBBERY_RESPONSE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0446A5E0",
 "calls": 29,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_TRIGGER_PED_ROBBERY_RESPONSE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 14446b070: ped component 144f013e0 (event response) +0x120, 142cf3e10(list, ped, hash); scripts pass 0xBBD57BED = joaat \"empty\"; sorted inside the robbery block, meaning of the list not read"
}
```
