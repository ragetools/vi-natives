---
ns: AUDIO
confidence: rage.tools estimate low
---
## _TUNE_PLAYER_RADIO

```c
// 0xCCF4C8D984F88D22
void _TUNE_PLAYER_RADIO(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BFA680",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_TUNE_PLAYER_RADIO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: bool -> 144bfb0b0: station 140643db0(DAT_14ab5cdf8, 1) (override, else list +0xf90), then 142432610(station, 8, id, bool) like 0x40AA; vehicleracing calls it with 0 when the chosen station hash is 'off' (0x077E9145) and before _TRIGGER_MUSIC_EVENT_WITH_HASH, introprologue after DELETE_ALL_TRAINS; sorts after 0x40AA"
}
```
