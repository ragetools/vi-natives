---
ns: ENTITY
confidence: rage.tools estimate low
---
## _RESET_CARRIABLE_STATE_OF_ENTITIES

```c
// 0x7B825B109C4BF96D
void _RESET_CARRIABLE_STATE_OF_ENTITIES(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C11C90",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "ENTITY::_RESET_CARRIABLE_STATE_OF_ENTITIES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (array of entities) -> 143c28d60: for each entity (14133bbd0) with component 144de6230 clears bit 6 of +0x53 of component 144ef6280 and calls 141d0b690(component 1450da490, 2); scripts pass a one-element array right before DETACH_CARRIABLE_ENTITY; meaning guessed"
}
```
