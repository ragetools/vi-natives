---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _SET_BUDDY_STATE

```c
// 0x13066B13F0A0EA11
void _SET_BUDDY_STATE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD5DF0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, int) -> 144be38c0: component 1407ba8d0 +8 -> 1439a7530 -> 1437eb830 looks up joaat(\"Buddy\") (0x2C9C4E99) on the ped's behaviour object and sets the int; gangescape calls it beside 0xF304/0xC753/0x5002 state updates; _SET_BREAKOUT_ARCHETYPE < x < SET_CONTROL_VALUE_NEXT_FRAME"
}
```
