---
ns: MAP
aliases: ["_REGISTER_INTERACTION_CUSTOM_ROUTE_BLIP"]
confidence: rage.tools estimate low
---
## _REGISTER_ENTITY_WAYPOINT

```c
// 0xFFE8FBF09FF2555D
void _REGISTER_ENTITY_WAYPOINT(Any p0, int p1);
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
 "estimate": "MAP::_REGISTER_ENTITY_WAYPOINT",
 "estimate_confidence": "low",
 "estimate_evidence": "Ignores arg 0; FUN_14450d1b0 builds a target from the blip (FUN_142822bf0) and calls FUN_142823b30 on the waypoint/route manager (shared with SET_WAYPOINT_OFF); one call in shared.cs."
}
```
