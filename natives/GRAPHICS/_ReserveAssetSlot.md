---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _RESERVE_ASSET_SLOT

```c
// 0xC00942940C1601B1
BOOL _RESERVE_ASSET_SLOT(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C11B70",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "GRAPHICS::_RESERVE_ASSET_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, BOOL) -> BOOL: 143c29110: same lookup as 0x38CD (1428c0d90, 1428be660) then 1428be200 on the found handle; one call; meaning guessed, sorts before _RESET_ALL_ATTACHED_PROPS"
}
```
