---
ns: AUDIO
confidence: rage.tools estimate low
---
## _AUDIO_ABORT_ALL_SCRIPT_SOUNDS

```c
// 0x4AE59B3EDA5FC337
void _AUDIO_ABORT_ALL_SCRIPT_SOUNDS();
```

## Research
```json
{
 "rva": "0x04BF11B0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "AUDIO::_AUDIO_ABORT_ALL_SCRIPT_SOUNDS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144c0fec0: stops every scripted speech slot in state 4 (FUN_145857fa0, shared with _STOP_SCRIPTED_PED_AMBIENT_SPEECH), FUN_142437860(1,1,250) and sets a flag +0x9e0; body folded with 0x783F/0xE7DB/0x5DCA, which scripts call in sibling switch cases; name is a guess"
}
```
