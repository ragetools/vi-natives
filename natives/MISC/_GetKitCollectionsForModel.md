---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_KIT_COLLECTIONS_FOR_MODEL

```c
// 0xE8BF3A800EA89901
Any _GET_KIT_COLLECTIONS_FOR_MODEL(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E86340",
 "calls": 12,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_KIT_COLLECTIONS_FOR_MODEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: model -> script array of class 0x5997E5F56D5B68C6 (unnamed type) built in the thread type table; always called with GET_ENTITY_MODEL(PLAYER_PED_ID); placed between the kit getters"
}
```
