---
ns: MISC
confidence: rage.tools estimate low
---
## _REMOVE_TAGGED_AREA_ALLOWANCE_FOR_ENTITY

```c
// 0x7BC0BE6506CAE7AA
void _REMOVE_TAGGED_AREA_ALLOWANCE_FOR_ENTITY(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C1AAC0",
 "calls": 182,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_REMOVE_TAGGED_AREA_ALLOWANCE_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: kept from first pass, nothing new: no bracket (0x3c18720 run has no anchor); 0x143c1c1c0 -> manager 0x1452005b0(0x9c), 0x141fc4c10 removes entity-list entries matching (requester, entity); its siblings 0x73AF/0x52A5/0x9347/0x3CC4 are themselves only low"
}
```
