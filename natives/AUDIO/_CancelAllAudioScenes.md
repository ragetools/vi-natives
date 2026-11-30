---
ns: AUDIO
aliases: ["_AUDIO_STOP_ALL_SCENES"]
confidence: rage.tools estimate low
---
## _CANCEL_ALL_AUDIO_SCENES

```c
// 0x6ECB2086C9366752
void _CANCEL_ALL_AUDIO_SCENES();
```

## Research
```json
{
 "rva": "0x04BF2620",
 "calls": 13,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "AUDIO::_CANCEL_ALL_AUDIO_SCENES",
 "estimate_confidence": "low",
 "estimate_evidence": "Sets one request byte +0x977 on the audio manager (DAT_14ab5cdf8); scripts call it after stopping their sounds or on a mission state change; the noun is a guess."
}
```
