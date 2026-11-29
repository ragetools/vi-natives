---
ns: DATAFILE
confidence: rage.tools exe-behaviour-medium
---
## _PARSEDDATA_GET_SUBNODES

```c
// 0x27562CE5E8973564
BOOL _PARSEDDATA_GET_SUBNODES(int p0, int p1, Any* p2, Any* p3);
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
 "rva": "0x03CD4EF0",
 "calls": 9,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(file, node, array, &count) -> bool more: 141663aa0; scripts call it in a do/while with a 16-slot array, copy count entries (node ids, then read with the 0x8D85 family) and loop while it returns true; sorts between _PARSEDDATA_GET_NUM_CHILDREN and PARSEDDATA_IS_FILE_LOADED, so not CHILDREN"
}
```
