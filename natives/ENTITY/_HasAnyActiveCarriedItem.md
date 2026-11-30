---
ns: ENTITY
confidence: rage.tools estimate low
---
## _HAS_ANY_ACTIVE_CARRIED_ITEM

```c
// 0x40685E48ED5D7DE5
BOOL _HAS_ANY_ACTIVE_CARRIED_ITEM(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04469460",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_HAS_ANY_ACTIVE_CARRIED_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "14446cc60: entity component via 142dd7440(entity+0x9c); 143c03af0 returns true when any entry (count +0x14, ptrs +0x18) has byte +0x84 != 1; scripts return early when an entity in a list has it; subsystem not identified"
}
```
