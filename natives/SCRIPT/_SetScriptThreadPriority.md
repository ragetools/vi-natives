---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SET_SCRIPT_THREAD_PRIORITY

```c
// 0x8CABC09D884F1D98
void _SET_SCRIPT_THREAD_PRIORITY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDB690",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_SCRIPT_THREAD_PRIORITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (thread id,int): FUN_141907520 resolves the thread (FUN_144f61f30), skips state 7 and vfunc +0x58 false, stores the byte at thread+0x3b3; scripts pass GET_ID_OF_THIS_THREAD() with 0, 1, 7, 10, 11; block after SET_SCENARIO_PED_DENSITY_MULTIPLIER_THIS_FRAME is unordered by its anchors (SET_SC..SH run), SET_SCRIPT fits; the field's meaning is a guess"
}
```
