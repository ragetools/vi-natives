---
ns: OBJECT
confidence: rage.tools estimate low
---
## _REMOVE_MAP_ENTITY_DEBRIS

```c
// 0x4EEB383E9AF1CFD9
void _REMOVE_MAP_ENTITY_DEBRIS(Any p0);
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
 "estimate": "OBJECT::_REMOVE_MAP_ENTITY_DEBRIS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (script object) -> 143c29a00: 1423d75d0 expands it to a list of hashes, each looked up in map DAT_14a024230, and every object of each entry is passed to 145248740(144e3bfa0(), DAT_14999b2ec); one call; name from the earlier estimate, unverified; bracket REMOVE_ENTITY_TAG..REMOVE_MODEL_HIDE"
}
```
