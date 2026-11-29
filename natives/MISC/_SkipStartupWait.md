---
ns: MISC
confidence: rage.tools estimate low
---
## _SKIP_STARTUP_WAIT

```c
// 0xBD005E57FD17BD69
void _SKIP_STARTUP_WAIT();
```

## Research
```json
{
 "rva": "0x03E924C0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_SKIP_STARTUP_WAIT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): DAT_1498f78a0 = 1; read by 143eba4d0 (flag OR !143de0e00), which gates 1421b6ee0, the wait step of the state machine 0x1471275f8 that holds 0x1498f84aa (see 0xF8878CED); 143eba4f0 clears it once consumed; called next to 0x0A448C7B(0)"
}
```
