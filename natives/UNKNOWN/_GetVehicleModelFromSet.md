---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _GET_VEHICLE_MODEL_FROM_SET

```c
// 0x132937CB80C520A3
void _GET_VEHICLE_MODEL_FROM_SET(int p0, Any* p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A8C4F0",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "UNKNOWN::_GET_VEHICLE_MODEL_FROM_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int id,&out64,&outInt): 14213b970 sets outs to -1, finds record type 2 of manager DAT_14a9ec8e0 (1452afef0) and fills both via 1414ddc10; callers use the outputs as model/index next to GET_NUM_MODELS_IN_POPULATION_SET; bracket unordered (new run starts here)"
}
```
