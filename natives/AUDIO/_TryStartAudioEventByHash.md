---
ns: AUDIO
confidence: rage.tools estimate low
---
## _TRY_START_AUDIO_EVENT_BY_HASH

```c
// 0xAAF5D19F69153025
BOOL _TRY_START_AUDIO_EVENT_BY_HASH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BFA490",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_TRY_START_AUDIO_EVENT_BY_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: hash -> bool: 144bfb370: manager DAT_14764e3a0[0] (144ddb100(0)), find by hash (140194450 -> 144e7e150); when found builds message kind 2 (1401773e0(buf,2,id,8), id from 1419770a0(&id,8,0)) and sends it (14246fc60); returns found; clublaunchparty calls it with 0xF77ADCC7 after creating and playing a set sound (89D2/313C); twin 0xAAC8 sends kind 1; START/STOP is a guess"
}
```
