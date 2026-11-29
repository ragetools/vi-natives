---
ns: PED
confidence: rage.tools estimate low
---
## _GET_OVERRIDE_FLOAT_FOR_PED

```c
// 0x42FC214F767259A1
float _GET_OVERRIDE_FLOAT_FOR_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCB7F0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_OVERRIDE_FLOAT_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> float: if FUN_1430c85e0(id), FUN_1451b8b60(0, id) picks one of two curves 0x1463cbad0/0x1463cba80 by ped info bit +0x2b&8 and returns a bucket value; scripts poll it and update UI on change; placeholder name between _GET_NUM_RESERVED_AMBIENT_PEDS_READY and _GET_OWNING_THREAD_OF_PERSCHAR"
}
```
