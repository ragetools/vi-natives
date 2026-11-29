---
ns: AUDIO
confidence: rage.tools estimate low
---
## _AUDIO_STOP_ALL_SCENES

```c
// 0x6ECB2086C9366752
void _AUDIO_STOP_ALL_SCENES();
```

## Research
```json
{
 "rva": "0x04BF2620",
 "calls": 13,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "AUDIO::_AUDIO_STOP_ALL_SCENES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): FUN_144c0e650 -> FUN_1424629b0(DAT_14ab5cdf8), the audio manager 0xBB47's other path also uses (FUN_1407af4e0(DAT_14ab5cdf8, ...)); scripts call it after clearing their audio objects; what it resets is unknown; bracket _AUDIO_SOUNDBANK_SOUND_STOP < x < 0xEE56 < CANCEL_ALL_POLICE_REPORTS"
}
```
