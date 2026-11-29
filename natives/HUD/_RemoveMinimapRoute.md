---
ns: HUD
confidence: rage.tools estimate low
---
## _REMOVE_MINIMAP_ROUTE

```c
// 0xAD5DE3C4D6CD6A2C
int _REMOVE_MINIMAP_ROUTE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C110E0",
 "calls": 38,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_REMOVE_MINIMAP_ROUTE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id) -> 140bd3130(0x55, id) deletes script resource type 0x55 and returns 1; ids come from 0x3EE3 (3c06a90, before CREATE_MODEL_HIDE) built from a 12-cell struct; stunt programs next to REMOVE_BLIP; noun guessed; must sort in _REMOVE_ENTITY_TAG..REMOVE_MODEL_HIDE"
}
```
