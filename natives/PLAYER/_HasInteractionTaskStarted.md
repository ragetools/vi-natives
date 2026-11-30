---
ns: PLAYER
aliases: ["_HAS_PLAYER_ACTION_TASK_STARTED"]
confidence: rage.tools estimate low
---
## _HAS_INTERACTION_TASK_STARTED

```c
// 0x28C9D763666638E0
BOOL _HAS_INTERACTION_TASK_STARTED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x045026D0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_HAS_INTERACTION_TASK_STARTED",
 "estimate_confidence": "low",
 "estimate_evidence": "(interaction) -> bool: resolves the interaction (class 0xD5CBB7E8, same as 0x1E21), its ped +0x1f0 task +0xc40 of class 0x5F392DD0, true when progress +0x24 > 0; penthouse script polls it per actor."
}
```
