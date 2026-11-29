---
ns: PED
confidence: rage.tools estimate low
---
## _GET_ENTITY_PED_IS_INTERACTING_WITH

```c
// 0x060CE1CFB5EC3AE0
Entity _GET_ENTITY_PED_IS_INTERACTING_WITH(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCABB0",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "PED::_GET_ENTITY_PED_IS_INTERACTING_WITH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> entity handle: motion comp FUN_144d9f7c0 +0x1dc0 -> id +0x10 -> FUN_145876fa0, else FUN_142fd77b0(ped) id in the ped pool; FUN_1402a6520 makes the handle; scripts compare it with a mission entity within 5 m after GET_PED_IS_DOING_COMBAT_ROLL; the relation is unknown"
}
```
