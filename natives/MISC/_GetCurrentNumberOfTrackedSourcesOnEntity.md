---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_CURRENT_NUMBER_OF_TRACKED_SOURCES_ON_ENTITY

```c
// 0x4382DFD9B5266CA6
Hash _GET_CURRENT_NUMBER_OF_TRACKED_SOURCES_ON_ENTITY(Entity p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C09410",
 "calls": 8,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "MISC::_GET_CURRENT_NUMBER_OF_TRACKED_SOURCES_ON_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "1439ddb00 counts the same 0x290-byte records whose owner resolves to the entity, optionally matching the hash and a float threshold (+0xd4). Scripts call it on a tagged vehicle with four hashes."
}
```
