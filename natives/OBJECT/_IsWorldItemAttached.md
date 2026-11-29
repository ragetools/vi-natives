---
ns: OBJECT
confidence: rage.tools estimate low
---
## _IS_WORLD_ITEM_ATTACHED

```c
// 0xF8BC94CEA4A8CD35
BOOL _IS_WORLD_ITEM_ATTACHED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C0E30",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "OBJECT::_IS_WORLD_ITEM_ATTACHED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f3a40(entity): object only (type byte +0x30 == 4), FUN_1424b9c50: item component FUN_144fa4e80 +0x258 != 0; scripts skip an item entity when this, 0x744F or 0x9F46 hold, before _SET_ENTITY_CARRYING_FLAG"
}
```
