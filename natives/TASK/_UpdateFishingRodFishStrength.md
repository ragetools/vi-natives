---
ns: TASK
aliases: ["_UPDATE_ENTITY_BURN_RATE"]
confidence: rage.tools estimate low
---
## _UPDATE_FISHING_ROD_FISH_STRENGTH

```c
// 0x13271B19192BEE83
void _UPDATE_FISHING_ROD_FISH_STRENGTH(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A96BA0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_UPDATE_FISHING_ROD_FISH_STRENGTH",
 "estimate_confidence": "low",
 "estimate_evidence": "Same held-object sub-record 0xF8C4FCF4 as 0xD24B (chain shared with _SET_FISHING_BAIT), float +0x94; scripts feed a value that decays by 0.9 and halve it when the player gets 'Tired'. Noun is a guess."
}
```
