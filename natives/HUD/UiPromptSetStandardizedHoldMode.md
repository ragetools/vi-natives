---
ns: HUD
confidence: rage.tools exe-behaviour+list
---
## UI_PROMPT_SET_STANDARDIZED_HOLD_MODE

```c
// 0x97EAFF1094810C75
void UI_PROMPT_SET_STANDARDIZED_HOLD_MODE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450BF10",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(prompt, hash): skipped when 0, else 14050a8b0(prompt, hash, 0, 0, -1.0f), the hold-mode builder; native.ysc sets it from def+0x34 != 0 right after SET_PRESSED_TIMED_MODE and clears the default-mode flag; RDR2 name first in the SET_STANDARD_MODE..SET_TRANSPORT_MODE bracket, before 0xD1E3 and 0x62CF"
}
```
