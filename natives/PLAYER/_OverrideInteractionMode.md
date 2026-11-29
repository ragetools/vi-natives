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
 "estimate_evidence": "confidence:low: (bool, int): FUN_142870320 push/pop of DAT_146d3189c with ref count DAT_1478b22a0, calls vfunc +0x120 of an object with +0x68 == 9 on change; values 0/1/3/4; what is overridden is unknown"
}
```
