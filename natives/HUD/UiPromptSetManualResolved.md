---
ns: HUD
confidence: rage.tools exe-behaviour+list-medium
---
## UI_PROMPT_SET_MANUAL_RESOLVED

```c
// 0xE5F7625EAC31B93F
void UI_PROMPT_SET_MANUAL_RESOLVED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450BA20",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(prompt, bool): 14450c690 stores the bool at prompt +0xdb, clears +0xe0 and (when set) +0xda; the only RDR2 bool setter that sorts after SET_HOLD_MODE (0x8790) and before SET_MASH_AUTO_FILL_MODE; native.ysc passes a context-definition byte after CONTEXT_SET_RADIUS, so the meaning is not confirmed"
}
```
