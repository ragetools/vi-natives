---
ns: AUDIO
confidence: rage.tools estimate low
---
## _CLEAR_ACTIVE_SCENE_AUDIO

```c
// 0xF9059D2F1C83F07A
void _CLEAR_ACTIVE_SCENE_AUDIO();
```

## Research
```json
{
 "rva": "0x04BFAC80",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "AUDIO::_CLEAR_ACTIVE_SCENE_AUDIO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: no args -> 1457f5a10: DAT_14aaf3d1c = 0 and clears the four maps 0x14aaf3d20/da0/e20/ea0 (1419ab1a0) that 0x19DE's hash gates; storyhubs calls it right after _STOP_ALL_SCRIPTED_CONVERSIONS, moneyescort on cleanup; counterpart of 0x19DE"
}
```
