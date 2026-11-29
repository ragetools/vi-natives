---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _RELEASE_OUTFIT_COLLECTION

```c
// 0x8D7FC24751107432
void _RELEASE_OUTFIT_COLLECTION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E8EE50",
 "calls": 273,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(handle): FUN_143e9a140 frees the slot (FUN_141ad8a70) of the outfit collection pool unless FUN_142776b30 still holds it (perschar-owned); scripts release the handles 0xF3C8 created and set them to -1; between PIN_INTERIOR_IN_MEMORY and REMOVE_DISPATCH_SPAWN_BLOCKING_AREA"
}
```
