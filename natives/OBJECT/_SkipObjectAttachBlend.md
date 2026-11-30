---
ns: OBJECT
aliases: ["_SHATTER_OBJECT"]
confidence: rage.tools estimate low
---
## _SKIP_OBJECT_ATTACH_BLEND

```c
// 0x77C9FD563BA89632
void _SKIP_OBJECT_ATTACH_BLEND(Object p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A95560",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "OBJECT::_SKIP_OBJECT_ATTACH_BLEND",
 "estimate_confidence": "low",
 "estimate_evidence": "Object item component: if an item interaction 0x17/0x61 is allowed, builds a component 0x1000d record with the item's fields and 1.0f via 142523f50; one call right after ATTACH_ENTITY_TO_ENTITY to a ped bone. Action is a guess."
}
```
