---
ns: AUDIO
confidence: rage.tools estimate low
---
## _AUDIO_ABORT_SCRIPT_AUDIO

```c
// 0x783FA32D64D39358
void _AUDIO_ABORT_SCRIPT_AUDIO();
```

## Research
```json
{
 "rva": "0x04BF11F0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "AUDIO::_AUDIO_ABORT_SCRIPT_AUDIO",
 "estimate_confidence": "low",
 "estimate_evidence": "same folded body as 0x4AE5 (thunk FUN_144c0fec0: stop all scripted speech slots, stop with 250 ms, flag); called in case 2 of the same switch; placed by order only, between 0x4AE5 and 0xE7DB"
}
```
