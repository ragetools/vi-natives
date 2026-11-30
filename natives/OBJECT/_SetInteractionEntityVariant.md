---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_INTERACTION_ENTITY_VARIANT

```c
// 0xE7F6642277E42D09
void _SET_INTERACTION_ENTITY_VARIANT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C3390",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_INTERACTION_ENTITY_VARIANT",
 "estimate_confidence": "low",
 "estimate_evidence": "Dynamic entity component 0x22 (added deferred when missing), sub-object int +0xb58 = value; scripts pass 0 right after _REGISTER_LOOTABLE_ENTITY on itemset/pickup entities"
}
```
