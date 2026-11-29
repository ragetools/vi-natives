---
ns: ENTITY
confidence: rage.tools estimate medium
---
## _SET_ENTITY_THREAT_TIER

```c
// 0x734164F8B4BC9453
void _SET_ENTITY_THREAT_TIER(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C14E30",
 "calls": 196,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_THREAT_TIER",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among SET_ENTITY_RENDER_SCORCHED < SET_ENTITY_ROTATION_PARALLEL_TO_LINE < SET_ENTITY_ROTATION < SET_ENTITY_SHOULD_FREEZE_WAITING_ON_COLLISION < SET_ENTITY_THREAT_TIER < SET_ENTITY_TARGETTABLE < SET_ENTITY_VELOCITY < SET_ENTITY_VISIBLE < SET_EVENT_TRACKER_FOR_PED; "
}
```
