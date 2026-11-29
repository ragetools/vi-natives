---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_POOL_TABLE_ENTITY

```c
// 0xC8F5969A8EA2F52B
void _SET_POOL_TABLE_ENTITY(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E91280",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_SET_POOL_TABLE_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, pool table id) -> void: resolves a CEntity (140350170) and 1438fea10 sets the table's entity reference +0x5e0 and flag +0x5f0; table, cue or rack is unread; 0x1447 between 0317 and C8F5 is a pool setter too, so its wave 3 name _SET_PROXY_ENABLED does not hold"
}
```
