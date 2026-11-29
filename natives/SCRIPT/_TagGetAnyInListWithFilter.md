---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_ANY_IN_LIST_WITH_FILTER

```c
// 0x61DE3301D84733A6
int _TAG_GET_ANY_IN_LIST_WITH_FILTER(unsigned int p0, unsigned int p1, Any p2, Any p3, Any p4, Any p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x044664F0",
 "calls": 2,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "(list, scope, 4-cell filter) -> int: 144477300 iterates the list in scope (142a1d810) and returns the first tag whose label hashes (141817e90) pass the filter (141817dd0), else -1; scripts feed it to _TAG_GET_NODE_DATA; between _TAG_GET_ANY_ENTITY_DATA and shipped _TAG_GET_AREA"
}
```
