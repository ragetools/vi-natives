---
ns: HUD
confidence: rage.tools exe-behaviour+list
---
## UI_PROMPT_SET_HOLD_MODE

```c
// 0x8790E747CED66069
void UI_PROMPT_SET_HOLD_MODE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450B9D0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(prompt, int ms): ignored unless ms > 0, then 1422dbb20 builds a 0x58-byte mode object on the prompt; native.ysc sets it from def+0x38 > 0 beside PRESSED_TIMED_MODE (0x30) and STANDARDIZED_HOLD_MODE (0x34) and clears its default-mode flag; RDR2 name, sorts between SET_HOLD_INDEFINITELY_MODE and SET_MASH_AUTO_FILL_MODE where the only other list name is SET_MANUAL_RESOLVED (bool)"
}
```
