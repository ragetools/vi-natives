---
ns: GRAPHICS
aliases: ["_GET_AVAILABLE_LOCAL_PHOTO_HANDLE"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _GET_AVAILABLE_LOCAL_PHOTOS

```c
// 0xFB43FED3F2BB8213
void _GET_AVAILABLE_LOCAL_PHOTOS(Any* outArray);
```

## Parameters
* **outArray**:

## Research
```json
{
 "rva": "0x03C08C80",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "143c31860: builds a script array sized by 1428bde10 (the count _GET_CURRENT_NUMBER_OF_LOCAL_PHOTOS and _GET_LAST_COMPLETED_SORTED_LIST_OF_PHOTOS use) for gallery flags (1), fills it (1428be530) into *out. Scripts take the last element as a photo index. | adjudicated (A)"
}
```
