---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_HASH_OF_LOCATION_TYPE

```c
// 0xD2C1EBD7A96107A6
int _GET_HASH_OF_LOCATION_TYPE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD2080",
 "calls": 23,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(location hash) -> hash: thunk_FUN_142f69430 = location record (FUN_142f04fe0) -> +8 definition first dword; results compared with 0xFF992F08 \"shootingrange\" and other place-type hashes; must sort before _GET_HOURS_FROM_SECONDS (handler after it), so GET_H before HOURS"
}
```
