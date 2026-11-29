---
ns: PERSCHAR
aliases: ["VI_GET_PERSISTENT_CHARACTER"]
confidence: rage.tools exe-behaviour-medium
---
## _QUERY_PERSCHAR_INDEX_FROM_HASH

```c
// 0xCFF4391AEED220A9
Entity _QUERY_PERSCHAR_INDEX_FROM_HASH(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD3B00",
 "calls": 12118,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "(hash)->2-cell perschar: FUN_144be5c70 looks the id hash up (thunk_FUN_145168730) and fills a perschar handle (FUN_140445690), else requests it over the network; scripts pass protagonist ids 0xD058819F/0x072B3FF4 and feed the result to _GET_PERSCHAR_PED_INDEX/_FORCE_DESPAWN_PERSCHAR; _0xE14D40F7 is its inverse (perschar->id hash); verb word guessed",
 "scripthook_vi_guess": "VI_GET_PERSISTENT_CHARACTER",
 "scripthook_vi_confidence": "verified-descriptive"
}
```
