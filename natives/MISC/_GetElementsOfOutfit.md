---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_ELEMENTS_OF_OUTFIT

```c
// 0x279EBA5C6B88DD2F
BOOL _GET_ELEMENTS_OF_OUTFIT(int p0, Any* p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E85370",
 "calls": 111,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(collection handle, out managed array, flags) -> bool: FUN_141143140 resolves the handle in the outfit collection pool (lock DAT_147895ab8), copies its 8-byte item entries into a new script array (skipping items FUN_1411d6060 rejects unless flag 1), counts them by item category into the array header, returns non-empty; scripts feed it _0x0E21(perschar, outfit) and loop the items; after GET_CRIME_D"
}
```
