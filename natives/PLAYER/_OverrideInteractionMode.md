---
ns: PLAYER
confidence: rage.tools estimate low
---
## _OVERRIDE_INTERACTION_MODE

```c
// 0x924B1FEF0B26A913
void _OVERRIDE_INTERACTION_MODE(BOOL p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045041F0",
 "calls": 143,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_OVERRIDE_INTERACTION_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "Same push/pop as 0x0CF3 on a second global, refreshing the active special ability of type 9 via vfunc +0x120; 143 calls with (1,1)/(0,1)/(1,0) around mission start and end."
}
```
