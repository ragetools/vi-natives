---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _ENABLE_PERSISTENT_CHARACTER

```c
// 0x3329A2F9532FE6AC
void _ENABLE_PERSISTENT_CHARACTER(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC9B50",
 "calls": 394,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "same perschar-by-hash lookup FUN_144fcd1c0; FUN_141110fc0(pc,0) clears +0x188 recursively; twin of 0x06270AD55E098FD2; ENABLE_CONTROL_ACTION < ENABLE_P < FIND_"
}
```
