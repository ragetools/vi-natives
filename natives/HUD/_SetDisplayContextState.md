---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_DISPLAY_CONTEXT_STATE

```c
// 0x4CEC6D72819958AA
void _SET_DISPLAY_CONTEXT_STATE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C2CA0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_DISPLAY_CONTEXT_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int) -> FUN_1444ef060: DAT_149e24da0 vfunc +0x68(int), the sibling of 0x9477 (+0x70); scripts pass an id when a flag is set; meaning a guess"
}
```
