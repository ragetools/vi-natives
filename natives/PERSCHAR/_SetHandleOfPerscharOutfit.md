---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _SET_HANDLE_OF_PERSCHAR_OUTFIT

```c
// 0xBCDD1890C94DD6E5
BOOL _SET_HANDLE_OF_PERSCHAR_OUTFIT(unsigned int p0, int p1, unsigned int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E90780",
 "calls": 26,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(perschar hash, collection handle, outfit hash) -> bool: FUN_143e96300 refuses when the outfit is perschar-held (FUN_142776b30) and a perschar or outfit is given, else FUN_1427c4960 checks the outfit key (FUN_142778150) and writes the pair into the perschar record (DAT_1478aba10, 0x948); scripts pass _REQUEST_OUTFIT_COLLECTION() as the handle; setter of _GET_HANDLE_OF_PERSCHAR_OUTFIT (0x0E21), und"
}
```
