---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_SCRIPT_ENTITY_ITEM_INFO

```c
// 0x8D895E22CC55EBB1
void _SET_SCRIPT_ENTITY_ITEM_INFO(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15EC0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_SCRIPT_ENTITY_ITEM_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CDynamicEntity via 1407ba630, pointer to a script struct) -> 143c23f40 adds a missing component (14052a0c0) and writes the struct into it; callers fill the struct beside ITEMDATABASE_FILLOUT_ITEM_INFO / _ITEMDATABASE_DOES_ITEM_HAVE_TAG; only the bracket (after BA22, before SET_SCRIPT_GFX_DRAW_ORDER) fixes SET_S[A-C] / SET_SCRIPT_[A-F]"
}
```
