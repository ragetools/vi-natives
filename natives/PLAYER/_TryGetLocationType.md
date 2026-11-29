---
ns: PLAYER
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_TYPE

```c
// 0xCD925ECB4523357F
BOOL _TRY_GET_LOCATION_TYPE(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0450A1F0",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_TRY_GET_LOCATION_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, int* out) -> bool via FUN_14450d930 (disassembly): finds the id in the swiss map DAT_149e24e78 (0x490-byte groups) and writes a type value; scripts pass ids from 0xFDE509DAE3D96C66 (2/1) and test out == 30/7/12, beside _IS_CONTENT_LOCATION_ENABLED; follows a run of ~30 one-call 3/1 and 4/1 handlers, so TRY_/TEST_ verbs fit before _UNLATCH_OBJECT_JOINT"
}
```
