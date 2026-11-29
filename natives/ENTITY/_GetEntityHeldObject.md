---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_ENTITY_HELD_OBJECT

```c
// 0x32B9C4778D77BFAA
Entity _GET_ENTITY_HELD_OBJECT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0A0B0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "ENTITY::_GET_ENTITY_HELD_OBJECT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> entity: 143c2ffd0: item component 144fa4e80 handle +0x3d0 resolved through pool table DAT_14abbe7c0 (1402a6520); called on PLAYER_PED_ID and compared with a stored object, and on a ped before SET_ENTITY_VISIBLE(x, 0); HELD sorts after GET_ENTITY_HEIGHT; meaning of +0x3d0 a guess"
}
```
