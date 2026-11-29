---
ns: MISC
confidence: rage.tools estimate low
---
## _BLOCK_GLOBAL_SPAWN_CHECKS

```c
// 0x3D9517BF6567B0CD
void _BLOCK_GLOBAL_SPAWN_CHECKS(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC6E40",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_BLOCK_GLOBAL_SPAWN_CHECKS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> 144bef390: DAT_14a9e88c8 = bool and DAT_14a9e88cc = current script thread (0 when false); read by several spatial query builders (14150d2e2, 14032db0a, 14160a7ec ORs 0x1000004 into a request); introprologue sets 1 and clears it; bracket BLOCK_ENTITY_DESPAWN..BLOCK_PED_GETUP; meaning guessed"
}
```
