---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_PED_CRIMES_OF_TYPE

```c
// 0x1B177E3B8759EB29
int _GET_PED_CRIMES_OF_TYPE(Entity p0, int p1, Entity p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03C1AF30",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "LAW::_GET_PED_CRIMES_OF_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "145daa150: like 0x5637 (law record map, script array out, count back) but filters by a hash via 1451ad320 instead of a category; script passes (e, p5, e, &ids) and returns false on an empty array."
}
```
