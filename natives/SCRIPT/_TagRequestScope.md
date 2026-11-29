---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_REQUEST_SCOPE

```c
// 0xD8B78D35D4740BA6
void _TAG_REQUEST_SCOPE(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04468310",
 "calls": 19,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "141d53b00->141d53cb0: per-script record (1417f8520), checks the scope map +0x130f8 for a (scope, variant) entry +0x10/+0x14 and creates it; call sites pass the scope struct's f_0/f_4 hashes and 1 right after registering the two scope callbacks 0x272F4B91CAB1B055/0x925DAE1ED40BB5A1, next to ped-pool budget checks"
}
```
