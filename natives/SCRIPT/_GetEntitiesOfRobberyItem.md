---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _GET_ENTITIES_OF_ROBBERY_ITEM

```c
// 0x9F6BE602193BA61B
void _GET_ENTITIES_OF_ROBBERY_ITEM(int p0, int p1, int p2, Entity p3, Any* p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04468DD0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "SCRIPT::_GET_ENTITIES_OF_ROBBERY_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, int, int, 2-cell struct, out array); 14446d250: 1417ac740(p1,p2,p3) = the robbery item lookup used by the robbery setters, checks vf0(0x10) and 142deb0d0, then allocates a script array of the thread-registered type 0x3ba100839f068d7 into *out; sorts before _GET_ENTITY_ROBBERY_INFO (GET_ENTITIES < GET_ENTITY_R)"
}
```
