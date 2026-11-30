---
ns: PED
aliases: ["_SET_TASK_TARGET_PED"]
confidence: rage.tools estimate low
---
## _SET_PED_CONVERSATION_PARTNER

```c
// 0x5360C148C87FE2BC
void _SET_PED_CONVERSATION_PARTNER(Ped p0, Ped p1, Entity p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BDBC80",
 "calls": 6,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_CONVERSATION_PARTNER",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves two peds and passes them plus a 2-cell value to FUN_144bdf090, which builds refs and writes into the first ped's component 0x25 +0xff0 record. Called right after TASK_LEAD_AND_CONVERSE / TASK_FOLLOW_AND_CONVERSE_WITH_PED."
}
```
