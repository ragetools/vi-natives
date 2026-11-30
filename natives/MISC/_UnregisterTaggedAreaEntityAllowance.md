---
ns: MISC
aliases: ["_REMOVE_TAGGED_AREA_ALLOWANCE_FOR_ENTITY"]
confidence: rage.tools estimate low
---
## _UNREGISTER_TAGGED_AREA_ENTITY_ALLOWANCE

```c
// 0x7BC0BE6506CAE7AA
void _UNREGISTER_TAGGED_AREA_ENTITY_ALLOWANCE(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C1AAC0",
 "calls": 182,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_UNREGISTER_TAGGED_AREA_ENTITY_ALLOWANCE",
 "estimate_confidence": "low",
 "estimate_evidence": "143c1c1c0 resolves the entity, gets manager 0x1452005b0(0x9c) and removes entries matching (requester, entity) via 141fc4c10; scripts call it with a hash and PLAYER_PED_ID / tagged peds. Sibling of 0x52A5 (all entries of a requester)."
}
```
