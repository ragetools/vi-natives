---
ns: COLLECTABLE
aliases: ["COLLECTABLE_HAS_ITEM_BEEN_FOUND"]
confidence: rage.tools estimate low
---
## _COLLECTABLE_GET_PART_FOUND

```c
// 0x83425A3D6CC38D18
BOOL _COLLECTABLE_GET_PART_FOUND(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CCF220",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "COLLECTABLE::_COLLECTABLE_GET_PART_FOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "143ce9e50 resolves the collectable record (14154f340 with 0) and returns its vfunc +0x60(index) bool; gamemodes wraps it next to a method returning _COLLECTABLE_GET_NUM_FOUND(p1)."
}
```
