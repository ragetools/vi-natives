---
ns: HUD
confidence: rage.tools exe-behaviour-medium
---
## _SET_MISSION_HUD_SHOW_TIMER

```c
// 0x0FEB1DD85C7F7C88
void _SET_MISSION_HUD_SHOW_TIMER(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDF20",
 "calls": 56,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(bool): gated setter (EDX=0 owner check) -> FUN_1423964c0 byte +0x18d, binding +0x70; script mirror f_A4, set with 0xA999 in one helper (duration, then this flag) and cleared on HUD reset; the timer reading rests on 0xA999's values"
}
```
