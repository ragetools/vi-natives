---
ns: MISC
confidence: rage.tools estimate low
---
## _UNLOAD_ALL_PENDING_ASSETS

```c
// 0xA69C6CB4B1160F03
void _UNLOAD_ALL_PENDING_ASSETS();
```

## Research
```json
{
 "rva": "0x03CD99C0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_UNLOAD_ALL_PENDING_ASSETS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): thunk 0x143b2b750 under lock 0x1492e1d50 releases every entry of array 0x1492e1db0 (count 0x1492e1dac) through 0x143b2af00, frees it and marks 0x1492e1d70; called with A47B when a flag is set; sorts before _UNLOAD_CAMERA_DATA_DICT; noun is a guess"
}
```
