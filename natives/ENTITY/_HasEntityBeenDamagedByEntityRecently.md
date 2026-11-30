---
ns: ENTITY
aliases: ["_HAS_CLEAR_LOS_TO_ENTITY_FOR_TIME"]
confidence: rage.tools exe-ghidra-medium
---
## _HAS_ENTITY_BEEN_DAMAGED_BY_ENTITY_RECENTLY

```c
// 0xA82B4234B92EEF97
BOOL _HAS_ENTITY_BEEN_DAMAGED_BY_ENTITY_RECENTLY(Entity p0, Entity damager, int timeMs, float minDamage);
```

## Parameters
* **p0**:
* **damager**:
* **timeMs**:
* **minDamage**:

## Return value

## Research
```json
{
 "rva": "0x04BCECD0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "(victim, damager, ms, float) -> damage-history component (shared with HAS_ENTITY_BEEN_DAMAGED_BY_* natives) +0x10: records (+0x370 count, stride 0x58) with source +8, time +0x30, amount +0x34, summed within ms; script: (entity, player, 3000, 0)",
 "estimate": "ENTITY::_HAS_CLEAR_LOS_TO_ENTITY_FOR_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity a, entity b, int ms, float) -> component FUN_1451e6790(a) +0x10 query FUN_1418e02c0(b, ms, float); script passes 3000; earlier estimate HAS_LINE_OF_SIGHT_TO_ENTITY_FOR_TIME reworded to sort before _HAS_EMOTIONAL_PRESET_LOADED"
}
```
