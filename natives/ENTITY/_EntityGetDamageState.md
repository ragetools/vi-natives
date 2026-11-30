---
ns: ENTITY
aliases: ["_EVALUATE_ENTITY_DAMAGE_STATE"]
confidence: rage.tools estimate low
---
## _ENTITY_GET_DAMAGE_STATE

```c
// 0x8F48D5374B35B565
int _ENTITY_GET_DAMAGE_STATE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C08070",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_ENTITY_GET_DAMAGE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "entity -> component 1451e6790 (the damage tracker also used by HAS_ENTITY_BEEN_DAMAGED_BY_*) int +0x90; script compares the result with 3/4/5"
}
```
