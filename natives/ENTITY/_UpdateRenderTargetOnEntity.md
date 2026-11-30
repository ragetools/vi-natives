---
ns: ENTITY
aliases: ["_UPDATE_PALETTE_ON_ENTITY"]
confidence: rage.tools estimate low
---
## _UPDATE_RENDER_TARGET_ON_ENTITY

```c
// 0x8322B5196D98C143
int _UPDATE_RENDER_TARGET_ON_ENTITY(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C17F90",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "ENTITY::_UPDATE_RENDER_TARGET_ON_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves entity, passes a raw value and slot to the same slot writer family as B385 (141a01960) without the bink conversion; always returns 1; the one caller skips it for -1."
}
```
