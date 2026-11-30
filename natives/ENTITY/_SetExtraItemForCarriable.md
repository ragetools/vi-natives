---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_EXTRA_ITEM_FOR_CARRIABLE

```c
// 0x6DDF1206165E7BFC
void _SET_EXTRA_ITEM_FOR_CARRIABLE(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15150",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_EXTRA_ITEM_FOR_CARRIABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Entity + item struct: carriable component 0x21, acts when its item slots +0x230..+0x278 are filled; shared.cs calls it instead of 11F7 for the same item when the target is a carriable."
}
```
