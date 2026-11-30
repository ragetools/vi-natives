---
ns: OBJECT
aliases: ["_REMOVE_MAP_ENTITY_DEBRIS"]
confidence: rage.tools estimate low
---
## _REMOVE_MAP_ENTITY_DECORATOR

```c
// 0x4EEB383E9AF1CFD9
void _REMOVE_MAP_ENTITY_DECORATOR(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C11090",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "OBJECT::_REMOVE_MAP_ENTITY_DECORATOR",
 "estimate_confidence": "low",
 "estimate_evidence": "Expands the 64-bit id to a list of hashes (store at 0x149df7928), looks each up in map 0x14a024230 and passes every object to 145248740 (shared with DECOR_REMOVE); single call in syntheticslab cleanup."
}
```
