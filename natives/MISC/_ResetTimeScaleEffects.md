---
ns: MISC
aliases: ["_RESET_SPEEDUP_HOLD"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _RESET_TIME_SCALE_EFFECTS

```c
// 0xE682DACD61620579
void _RESET_TIME_SCALE_EFFECTS();
```

## Research
```json
{
 "rva": "0x03E8FAD0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "No-arg; called in scene cleanup and just before MISC.SET_TIME_SCALE(1.0f) after a timer, so a slow-motion/time-effect reset. Guess from call sites. | third blind reading agrees: _RESET_TIME_SCALE_MODIFIER"
}
```
