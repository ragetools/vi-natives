---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_SHOULD_ENTITY_BE_TARGETABLE

```c
// 0x4B19141A09177B76
void _SET_SHOULD_ENTITY_BE_TARGETABLE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C16120",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_SHOULD_ENTITY_BE_TARGETABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, BOOL) -> 143c23d90: entity component 0x3b (1412b3d10 by +0x9c, created by 14052a0c0 if missing) bit0 of +0x10 set/cleared, then its change callback; called right after SET_OBJECT_TARGETTABLE(..,0) and before _SET_ENTITY_THREAT_TIER, and with 1 on a stolen helicopter; must sort before _SET_SHOULD_ENTITY_GLOW"
}
```
