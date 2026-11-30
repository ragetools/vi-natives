---
ns: PLAYER
aliases: ["GET_RANDOM_PED_MODEL_FOR_PLAYER"]
confidence: rage.tools estimate low
---
## _GET_STANDARD_NAME_HASH_FOR_PED_MODEL

```c
// 0xCE0179A02562841D
int _GET_STANDARD_NAME_HASH_FOR_PED_MODEL(Any p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04501E70",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_STANDARD_NAME_HASH_FOR_PED_MODEL",
 "estimate_confidence": "low",
 "estimate_evidence": "(model, int, int) -> name hash: model-info lookup, discoverable-name manager (shared with _GET_IS_DISCOVERED_CHARACTER_NAME_KNOWN) returns the name if discovered, else 0 or fallback hash 0x5524A1B5/0xB849CC12; wrapper sits beside _GET_DISCOVERABLE_NAME_HASH_FOR_MODEL."
}
```
