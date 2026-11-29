---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REGISTER_INTERACTION_CUSTOM_ROUTE_BLIP

```c
// 0xFFE8FBF09FF2555D
void _REGISTER_INTERACTION_CUSTOM_ROUTE_BLIP(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04504CB0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_REGISTER_INTERACTION_CUSTOM_ROUTE_BLIP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int ignored, blip) -> void: FUN_14450d1b0 builds a target from the blip and calls FUN_142823b30 on route component +0x1090, whose body only takes and drops lock +0xd48 (stubbed in this build); the script calls it when a value is set and 0xA39F (same helper) otherwise; name only satisfies the bracket 0x3E19..0x40CF"
}
```
