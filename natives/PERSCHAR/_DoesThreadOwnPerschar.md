---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _DOES_THREAD_OWN_PERSCHAR

```c
// 0x9AD9ECF1F2C77EED
BOOL _DOES_THREAD_OWN_PERSCHAR(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BC98A0",
 "calls": 174,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "FUN_141310340 reads the perschar owner (thread at record+0x348, priority byte at pc+0xd8) with the code of 0xC50B713D7C403882 and returns owner==arg1 && priority==arg2; scripts pass owner thread ids and priorities 3/4/8/11; vocabulary of DOES_THREAD_OWN_THIS_ENTITY"
}
```
