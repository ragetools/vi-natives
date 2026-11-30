---
ns: TASK
aliases: ["_UPDATE_ENTITY_BURN_LEVEL"]
confidence: rage.tools estimate low
---
## _UPDATE_FISHING_ROD_FISH_ACTIVITY

```c
// 0xD24BF2C8F2E87588
void _UPDATE_FISHING_ROD_FISH_ACTIVITY(Entity p0, float p1);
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
 "estimate": "TASK::_UPDATE_FISHING_ROD_FISH_ACTIVITY",
 "estimate_confidence": "low",
 "estimate_evidence": "Object or a ped's held object -> component 14523f870 -> sub-record 0xF8C4FCF4: float +0x9c = value; same chain as _SET_FISHING_BAIT. shared.story000 writes 0 when it resets its state. Noun is a guess."
}
```
