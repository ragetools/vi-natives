---
ns: TASK
aliases: ["_IS_GREETING_POSSIBLE"]
confidence: rage.tools estimate low
---
## _IS_HANDOVER_POSSIBLE

```c
// 0xAE3B9966F92561B0
BOOL _IS_HANDOVER_POSSIBLE(Ped p0, Ped p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044BFEA0",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "TASK::_IS_HANDOVER_POSSIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1436c4870(ped, other) == 1: reason-code validator (distance, area, parachute, boat mission, attachment, flags) of the 0x4FC2/0x1D67 interaction family; story checks player vs perschar ped and returns early when false"
}
```
