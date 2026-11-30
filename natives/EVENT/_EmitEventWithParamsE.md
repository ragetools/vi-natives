---
ns: EVENT
aliases: ["_FIRE_WORLD_EVENT"]
confidence: rage.tools estimate low
---
## _EMIT_EVENT_WITH_PARAMS_E

```c
// 0xD4675837367FB7A5
void _EMIT_EVENT_WITH_PARAMS_E(int p0, int p1, int p2, int p3, Entity p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x044BE0A0",
 "calls": 54,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "EVENT::_EMIT_EVENT_WITH_PARAMS_E",
 "estimate_confidence": "low",
 "estimate_evidence": "dispatcher 1444f6d10 with builder 140d8e2d0 (14262c320 twin, leaf vtable 146204870); used by worldevents.cs, storyhubs and story gamemodes"
}
```
