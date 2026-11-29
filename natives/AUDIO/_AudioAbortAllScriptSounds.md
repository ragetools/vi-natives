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
 "estimate_evidence": "confidence:low: (): thunk FUN_14243cf70: FUN_14243cfa0 (stops every slot of the DAT_14ab44500 array in state 4), FUN_142437860(1,1,250), FUN_142ab15a0(DAT_14ab7eca0); 0x783F, 0xE7DB and 0x5DCA run the identical body (release-stripped aliases?); bracket 0xFCBF < x < 0x4FFB < _AUDIO_ASSET_CREATE"
}
```
