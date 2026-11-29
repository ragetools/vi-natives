---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _TRACK_GET_NUM_ROUTES

```c
// 0xCF75935A65004674
BOOL _TRACK_GET_NUM_ROUTES(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A960F0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(track id, &count) -> bool: 142e10f90 finds the record in hash map DAT_14a4b9c58/60 (142e0fcf0) and writes its entry count +0x34; entries are 0x60-byte routes (+0x38 array); the script object made from the same id is class IRaceTrack (type_ED43BDC816683627 in names-types); the only caller loops i < count over 0xEC73/0x8C3B; must sort after 0xC678 (byte +0x50 of the same record)"
}
```
