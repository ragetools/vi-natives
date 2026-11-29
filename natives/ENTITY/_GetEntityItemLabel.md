---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_ENTITY_ITEM_LABEL

```c
// 0x2DAD857725B788D7
int _GET_ENTITY_ITEM_LABEL(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0A250",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_ENTITY_ITEM_LABEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (dynamic entity) -> hash: 142ff4f50(&out, entity, 0, 4) on component 1450da490 and item component 144fa4a90 resolves a hash; scripts box it as a HashString into formatted UI text; sorts after 0x06E02A93249AE9DD (interaction flag getter) and before _GET_ENTITY_LOCAL_BOUNDING_BOX"
}
```
