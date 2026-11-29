---
ns: TASK
confidence: rage.tools estimate low
---
## _DISABLE_PED_ITEM_INTERACTION

```c
// 0x4EDCD7C29AFBD6F0
BOOL _DISABLE_PED_ITEM_INTERACTION(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044BDA50",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_DISABLE_PED_ITEM_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool) -> bool; 1444f7160: ped interaction 140d6b730(id,0,0) (the lookup _TASK_CLEAR_ITEM_INTERACTION uses), 14308a8b0(interaction, bool); player ped 0/1 around config flags 843/987/988; sorts _CUFF_PED < x < 0xDCDA5E7A5BF07361 < DOES_BLIP_EXIST"
}
```
