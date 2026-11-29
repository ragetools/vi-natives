---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GRANT_INTERACTION_GROUP

```c
// 0x2BE0C75F0255927C
void _GRANT_INTERACTION_GROUP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x045024E0",
 "calls": 744,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_GRANT_INTERACTION_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction group): clears bit 1 of group flags +0x148 (FUN_1420f4b20); clear-group < clear-child < set-group < set-child (0x2BE0, 0x1E21, 0xEE18, 0xE269) between GET_WANTED_LEVEL_RADIUS and _HAS_PROP_SET_LOADED_2 (doubtful); verb pair still invented"
}
```
