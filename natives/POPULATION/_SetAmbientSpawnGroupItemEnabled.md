---
ns: POPULATION
confidence: rage.tools estimate low
---
## _SET_AMBIENT_SPAWN_GROUP_ITEM_ENABLED

```c
// 0x9A558B3E4F762C70
void _SET_AMBIENT_SPAWN_GROUP_ITEM_ENABLED(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04506150",
 "calls": 281,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "POPULATION::_SET_AMBIENT_SPAWN_GROUP_ITEM_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group index, child index, bool): FUN_145e53b40 -> FUN_1417e2ae0 sets child +0x5D, despawning its 0x1C-byte entries when false; child index from 0xA3C8; noun unsettled"
}
```
