---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_QUEUED_STATE_CLEARED

```c
// 0x160F24D0D535E0F7
void _SET_QUEUED_STATE_CLEARED();
```

## Research
```json
{
 "rva": "0x03CD8820",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_SET_QUEUED_STATE_CLEARED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): 0x145b3cfb0(1) -> 0x141d650f0(object 0x147bb4f18, 1) frees its 0x28-byte child and clears the flag byte at [0x147bb4f20] and +0x10; scripts call it when a state equals 5, before 0x3D5707022479A126; placeholder name that only keeps the bracket"
}
```
