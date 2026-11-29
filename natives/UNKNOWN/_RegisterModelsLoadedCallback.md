---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _REGISTER_MODELS_LOADED_CALLBACK

```c
// 0x0E65466DBDACA6B2
void _REGISTER_MODELS_LOADED_CALLBACK(Any p0, Any* p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04460C70",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "UNKNOWN::_REGISTER_MODELS_LOADED_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Delegate, array of model ids, int): 1416f5cf0 copies the array into a request tied to the callback; scripts pass GET_ENTITY_MODEL values; between PED_HAS_USE_SCENARIO_TASK and the remove pair; meaning guessed"
}
```
