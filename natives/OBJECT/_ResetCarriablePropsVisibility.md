---
ns: OBJECT
aliases: ["_RESET_CARRIABLE_STATE_OF_ENTITIES"]
confidence: rage.tools estimate low
---
## _RESET_CARRIABLE_PROPS_VISIBILITY

```c
// 0x7B825B109C4BF96D
void _RESET_CARRIABLE_PROPS_VISIBILITY(Any p0);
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
 "estimate": "OBJECT::_RESET_CARRIABLE_PROPS_VISIBILITY",
 "estimate_confidence": "low",
 "estimate_evidence": "(object array): per object with an attach parent clears the parent's +0x53 bit 0x40 and calls 141d0b690(comp, 2); undoes 0x7564; scripts call it after _SET_ENTITY_CARRYING_FLAG(e,8,0) and before DETACH_CARRIABLE_ENTITY."
}
```
