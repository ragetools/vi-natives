---
ns: STATS
confidence: rage.tools exe-behaviour-medium
---
## _STAT_ID_GET_UINT64

```c
// 0xA2198AE3A7ABEE4B
BOOL _STAT_ID_GET_UINT64(Any* p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04463E40",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(STAT_ID*, u64*) -> bool: 14447c900 resolves the id like STAT_ID_GET_INT (140ca35d0), checks it (140ca36d0) and reads through stats store vfunc +0x98 (GET_INT uses +0x60, GET_FLOAT +0x68, GET_BOOL +0x70) into a 64-bit out; scripts divide the result by 1000 against second counts; width/sign word from the decompiled ulong"
}
```
