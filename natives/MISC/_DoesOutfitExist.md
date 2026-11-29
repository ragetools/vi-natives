---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _DOES_OUTFIT_EXIST

```c
// 0x28E82D6395957260
BOOL _DOES_OUTFIT_EXIST(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E83D50",
 "calls": 21,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(byte db, hash) -> 1406d2a80 lookup in table DAT_14ab56730 + db*0x30 != 0; the same table (via 143e479a0) feeds 0x417D's IncludedKit[] list, and call sites test it before building IncludedKit arrays; sorts after _DOES_KIT_EXIST as handler order requires"
}
```
