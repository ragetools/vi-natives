---
ns: SCRIPT
aliases: ["_TAG_GET_OR_ADD_COMBAT_GOAL"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TAG_GET_OR_ADD_ANIMAL

```c
// 0x93A628ADC1909628
BOOL _TAG_GET_OR_ADD_ANIMAL(Hash tag, Hash scope);
```

## Parameters
* **tag**:
* **scope**:

## Return value

## Research
```json
{
 "rva": "0x04466CF0",
 "calls": 76,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(tag, scope) bool sharing the get-or-add helpers (PERSCHAR/SCENARIO_POINT/VOLUME); called for each list hash or the nearest. Noun is a guess, sorted among the GET_OR_ADD_* family. | third blind reading agrees: _TAG_GET_OR_ADD_ENTITY"
}
```
