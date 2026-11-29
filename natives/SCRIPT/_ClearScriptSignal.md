---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_SCRIPT_SIGNAL

```c
// 0x967A55034874451C
void _CLEAR_SCRIPT_SIGNAL(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x029CC1D0",
 "calls": 44,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "locked 0x29cc block; callee 1429d13b0 hashes key (arg0<<32|arg1) into map DAT_147bc4d28/d20 and drops the entry; scripts call it right after 0x53DA(hash,0) is true (consume pattern); pair of 0x1E5C/0x53DA; the noun SIGNAL is mine"
}
```
