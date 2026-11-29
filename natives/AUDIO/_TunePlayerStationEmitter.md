---
ns: AUDIO
confidence: rage.tools estimate low
---
## _TUNE_PLAYER_STATION_EMITTER

```c
// 0x5F757FE3CEA9DC72
BOOL _TUNE_PLAYER_STATION_EMITTER(BOOL p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BFA6D0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_TUNE_PLAYER_STATION_EMITTER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: bool -> bool: 144bfb050: same station as 0xCCF4 (140643db0(radio,1)), then returns 14245c5b0(station, id, bool), the emitter path wave-3 31B0 also takes; vehicleracing calls it (0) when the station hash is not 'off' while the 'off' branch calls 0xCCF4; must sort between 0xCCF4 and UNFREEZE_RADIO_STATION"
}
```
