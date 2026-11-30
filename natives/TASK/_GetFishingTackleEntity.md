---
ns: TASK
aliases: ["_GET_ENTITY_HELD_BY_ENTITY"]
confidence: rage.tools estimate low
---
## _GET_FISHING_TACKLE_ENTITY

```c
// 0x516CCA3A3FB37DC3
Entity _GET_FISHING_TACKLE_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83230",
 "calls": 19,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "TASK::_GET_FISHING_TACKLE_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "Same rod resolver 144ab2530 and component entry 0xF8C4FCF4 as the fishing-line natives; returns the entity handle at +0x48 of that entry. The fishing story script reads GET_ENTITY_COORDS of the result after DOES_ENTITY_EXIST."
}
```
