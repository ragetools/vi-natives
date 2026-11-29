---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _RELEASE_ITEM_ASSET

```c
// 0xC75AFFF3EE78692B
void _RELEASE_ITEM_ASSET(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8CBB0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(item key) -> thunk 143815240 (not decompilable); shared.cs calls it for every key of the previous set after requesting the new keys with 0x813B, then replaces the set: the unload half; RELEASE_ITEM sorts before RELEASE_LOCK_VOLUME as the bracket needs"
}
```
