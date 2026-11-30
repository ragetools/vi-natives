---
ns: ITEMDATABASE
aliases: ["_GET_INSTANCE_HAS_COMPONENT_OF_KIND"]
confidence: rage.tools estimate low
---
## _GET_INSTANCE_ITEM_HAS_COMPONENT_OF_KIND

```c
// 0xAABEA727DE03C1ED
BOOL _GET_INSTANCE_ITEM_HAS_COMPONENT_OF_KIND(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83540",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_GET_INSTANCE_ITEM_HAS_COMPONENT_OF_KIND",
 "estimate_confidence": "low",
 "estimate_evidence": "Lock-free: instance pool 14a922ec8 record guid -> content map 14a922c08 entry, then 141fc5960(entry, 2, ...) queries a component of kind 2 and returns whether found. gamemodes checks it before the content-flag test."
}
```
