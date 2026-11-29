---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_AMBIENT_POPULATION

```c
// 0xDDC1721536129101
void _CLEAR_AMBIENT_POPULATION();
```

## Research
```json
{
 "rva": "0x03CCE090",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_AMBIENT_POPULATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): 143cea980 sets the one-shot byte DAT_1492dfac0 = 1 (read by 1402e3f10, cleared by 143ceca30 after 14451bbe0); the only call is in a fade handler beside ambient vehicle range and road population toggles, when the fade reaches 0; target system not traced; bracket _CHAL_IS_GOAL_COMPLETE.._CLEAR_CAM_DOF_PARAMS"
}
```
