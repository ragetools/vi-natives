---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SYNC_GET_DATA_FOR_MODEL

```c
// 0xDBE365C142E3A6C4
BOOL _SYNC_GET_DATA_FOR_MODEL(int p0, Any p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04465680",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_SYNC_GET_DATA_FOR_MODEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, model, &out) -> bool; scripts pass GET_ENTITY_MODEL of an entity and break on success; placeholder"
}
```
