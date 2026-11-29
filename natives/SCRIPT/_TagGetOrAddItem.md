---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_OR_ADD_ITEM

```c
// 0x146B1CD1E0D9C3C3
BOOL _TAG_GET_OR_ADD_ITEM(unsigned int p0, unsigned int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04466D50",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_GET_OR_ADD_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (tag, scope, 7-byte flags) -> 144475370 -> 142a06570: MOV [rsp+0x20],0xA22723E1; CALL 1429fa0f0, the generic worker that 0x71F7 (0x34D90761 ped), 0x9ED0 (prop) and 0x5030 (vehicle) use; 0xA22723E1 is the type of _TAG_GET_ITEM_ENTITY (0x6F91), hence ITEM; returns index != -1"
}
```
