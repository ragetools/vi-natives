---
ns: DATAFILE
confidence: rage.tools exe-behaviour-medium
---
## _PARSEDDATA_FIND_CHILD

```c
// 0x989C88F1B5DBE932
BOOL _PARSEDDATA_FIND_CHILD(int p0, int p1, Any* p2, int p3);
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
 "rva": "0x03CD4E30",
 "calls": 12,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(file, name hash, &index, parent index) -> FUN_143ce0e60 on DAT_14aad45a0 parsed files: resolves the parent node, looks the child up by name (FUN_141f67920) and writes its 16-bit index; scripts call _PARSEDDATA_UNLOAD_FILE on failure and walk children with it; sorts before _PARSEDDATA_GET_NUM_CHILDREN"
}
```
