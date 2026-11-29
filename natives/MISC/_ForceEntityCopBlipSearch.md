---
ns: MISC
confidence: rage.tools estimate low
---
## _FORCE_ENTITY_COP_BLIP_SEARCH

```c
// 0xD7387DCE9FF752DA
void _FORCE_ENTITY_COP_BLIP_SEARCH(Any p0, Any p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03E846E0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_FORCE_ENTITY_COP_BLIP_SEARCH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: empty stub; called (entity,1) when the cop blip state==1, (entity,0) otherwise; sorts after 1B2F and 445E, before FORCE_LIGHTNING_FLASH"
}
```
