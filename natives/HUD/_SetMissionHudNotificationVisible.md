---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_NOTIFICATION_VISIBLE

```c
// 0x63DCA37ACEEB4F2E
void _SET_MISSION_HUD_NOTIFICATION_VISIBLE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDBA0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_NOTIFICATION_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): gated setter -> FUN_142396b10 writes byte +0x19d (last field, reset last in FUN_142396b50); scripts mirror it in HUD object f_108, 0 on reset/teardown and 1 in one place; sorts between MENU_SELECTION and OBJECTIVE_VISIBLE of the wave-3 family; meaning guessed"
}
```
