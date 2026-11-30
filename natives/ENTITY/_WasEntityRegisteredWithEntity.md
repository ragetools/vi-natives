---
ns: ENTITY
aliases: ["_WAS_ENTITY_LINKED_TO_ENTITY"]
confidence: rage.tools estimate low
---
## _WAS_ENTITY_REGISTERED_WITH_ENTITY

```c
// 0xD02B687D871EB9E6
BOOL _WAS_ENTITY_REGISTERED_WITH_ENTITY(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C184E0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "ENTITY::_WAS_ENTITY_REGISTERED_WITH_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "Gets a component of entity A via its +0x9c index and scans a 0x30-stride list for entity B's handle; script returns early when true. List meaning (damage/contact) is a guess."
}
```
