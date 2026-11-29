---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_ITEM_ENTITY

```c
// 0x6F91CCCA2BDFBA5F
Entity _TAG_GET_ITEM_ENTITY(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04466A00",
 "calls": 1586,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "SCRIPT::_TAG_GET_ITEM_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 145bdbca0 -> 145cda660: MOV R9D,0xa22723e1; JMP 140c14570 (tag -> entity of record type 0xA22723E1, not in the text table and not ped/prop/pickup/weaponpickup/vehicle/train/volume); callers TASK_CARRIABLE, _SET_ENTITY_CARRYING_FLAG; name must sort between _TAG_GET_HASHES_OF_LIST_IN_SCOPE and _TAG_GET_LIST_COUNT; the type word is a guess"
}
```
