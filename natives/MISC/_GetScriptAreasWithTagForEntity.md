---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_SCRIPT_AREAS_WITH_TAG_FOR_ENTITY

```c
// 0xD33A36F05720C2D7
void _GET_SCRIPT_AREAS_WITH_TAG_FOR_ENTITY(int p0, Entity p1, int p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03C19B40",
 "calls": 10,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "MISC::_GET_SCRIPT_AREAS_WITH_TAG_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143c1e640(int p0, entity, hash, out*): entity 140350170 -> 141aee740 map keyed (p0, current script 144f61e80) -> record +0x88 list of areas; collects up to 64 area ids (+0x14) whose tag extension holds the hash (single +8, array +0x10 or hash set +0x28) into the out array; what p0 is is not settled"
}
```
