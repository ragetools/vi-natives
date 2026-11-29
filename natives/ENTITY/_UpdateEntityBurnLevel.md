---
ns: ENTITY
confidence: rage.tools estimate low
---
## _UPDATE_ENTITY_BURN_LEVEL

```c
// 0xD24BF2C8F2E87588
void _UPDATE_ENTITY_BURN_LEVEL(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A96B40",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_UPDATE_ENTITY_BURN_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, float) -> FUN_144a98e70: entity component FUN_14523f870, sub-record by hash 0xF8C4FCF4 (FUN_145050850 over +0x754/+0x758), float +0x9c = value; scripts write 0 in a shared cleanup; bracket ..USE_WAYPOINT_RECORDING_AS_ASSISTED_MOVEMENT_ROUTE; meaning not read"
}
```
