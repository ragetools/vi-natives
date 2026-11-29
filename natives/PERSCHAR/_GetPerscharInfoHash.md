---
ns: PERSCHAR
aliases: ["VI_GET_PERSCHAR_CHARACTER_HASH"]
confidence: rage.tools exe-behaviour-medium
---
## _GET_PERSCHAR_INFO_HASH

```c
// 0xE14D40F7F7B2B95D
int _GET_PERSCHAR_INFO_HASH(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCDE10",
 "calls": 10410,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "resolves the perschar handle (FUN_140445600) and returns the first dword of *(pc+0x50); 10410 calls as X(_GET_PERSCHAR_INDEX_FROM_PED_INDEX(ped))==0x072B3FF4, the protagonist hash also passed to 0xCFF4391AEED220A9; handler between _GET_PERSCHAR_INDEX_FROM_PED_INDEX and _GET_PERSCHAR_MODEL_NAME",
 "scripthook_vi_guess": "VI_GET_PERSCHAR_CHARACTER_HASH",
 "scripthook_vi_confidence": "verified-descriptive"
}
```
