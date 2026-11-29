---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_OR_ADD_COMBAT_GOAL

```c
// 0x93A628ADC1909628
BOOL _TAG_GET_OR_ADD_COMBAT_GOAL(unsigned int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04466CF0",
 "calls": 76,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_GET_OR_ADD_COMBAT_GOAL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (tag, scope) -> 145c64d20 -> 141eb3340: finds or adds the tag entry in scope list +0x178 (the list the combat-goal data getter 0x0466 reads), sets state 2 (14299b820) and queues job 9; returns index != -1; family of 0x71F7 (wave name GET_OR_ADD_SCOPE_ENTRY, whose type is ped)"
}
```
