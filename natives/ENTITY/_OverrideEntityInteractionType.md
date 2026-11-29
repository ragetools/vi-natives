---
ns: ENTITY
confidence: rage.tools estimate low
---
## _OVERRIDE_ENTITY_INTERACTION_TYPE

```c
// 0x977B4F1DC245AD87
void _OVERRIDE_ENTITY_INTERACTION_TYPE(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C0F910",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_OVERRIDE_ENTITY_INTERACTION_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, hash) -> 14302d800: validates the hash (1417896e0), writes it to component 1450da490 +0xaf4, or queues component 0x21 creation carrying it; 0 clears; literals 0xF60FE8B1/0xD429B6BC unresolved; bracket _NUM_PIXELS_VISIBLE_AT_TRACKED_POINT..PIN_CLOSEST_MAP_ENTITY"
}
```
