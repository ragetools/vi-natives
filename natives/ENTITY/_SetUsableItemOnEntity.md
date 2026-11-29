---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_USABLE_ITEM_ON_ENTITY

```c
// 0x489EE2373C24DB9B
void _SET_USABLE_ITEM_ON_ENTITY(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C16B80",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_USABLE_ITEM_ON_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CDynamicEntity, hash or 0) -> 1458ce420: definition found by hash in table DAT_14a02e2c8 (1400ff260) stored in entity component 0x21 (+0xa90) and refreshed (14194ede0); scripts pass 0x06292046 / 0xDE6B149A next to _SET_ENTITY_CARRYING_FLAG and SET_LOOTING_FLAG and 0 to clear; real bracket SET_TR..START_ENTITY_FIRE (particle anchors unreliable)"
}
```
