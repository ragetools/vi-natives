---
ns: MISC
confidence: rage.tools estimate low
---
## _ACKNOWLEDGE_STATE_CHANGE

```c
// 0x4D57816AC4DF0CF7
void _ACKNOWLEDGE_STATE_CHANGE();
```

## Research
```json
{
 "rva": "0x044FBA00",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_ACKNOWLEDGE_STATE_CHANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): FUN_14588cf90 -> FUN_1418939e0 on singleton 0x147bc4720: clears global 0x149df77c8 and sets byte +0x38 = 1; 0x503A does the same to every child in 0x147bc4780 (count 0x147bc477c); scripts call 0x503A first and this last in one setup function; first in the run before ACTIVATE_PHYSICS; system unidentified"
}
```
