---
ns: AUDIO
confidence: rage.tools estimate low
---
## _AUDIO_ABORT_SCRIPT_SOUNDS

```c
// 0xE7DBA8155338C1E0
void _AUDIO_ABORT_SCRIPT_SOUNDS();
```

## Research
```json
{
 "rva": "0x04BF1230",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "AUDIO::_AUDIO_ABORT_SCRIPT_SOUNDS",
 "estimate_confidence": "low",
 "estimate_evidence": "same folded body as 0x4AE5 (thunk FUN_144c0fec0 stopping scripted speech slots); called in case 1 of the same switch; placed by order only, between 0x783F and 0x5DCA"
}
```
