---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _IS_PERSCHAR_TIMESTAMP_VALID

```c
// 0x7A514E53A338357C
BOOL _IS_PERSCHAR_TIMESTAMP_VALID(int p0, Any* p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8C230",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(perschar hash, &time, &elapsed) -> bool: finds the 0x948-byte record in DAT_1478aba10 (1427c8a10), false when +0x30 is 0, else outputs +0x30 and now (1427c2f60, the character's stat 0x90739940) minus +0x38; script compares the elapsed value with 86400"
}
```
