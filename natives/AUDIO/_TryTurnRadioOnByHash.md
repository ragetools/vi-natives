---
ns: AUDIO
aliases: ["_TRY_STOP_AUDIO_EVENT_BY_HASH"]
confidence: rage.tools estimate low
---
## _TRY_TURN_RADIO_ON_BY_HASH

```c
// 0xAAC8A97B64B0F9E2
BOOL _TRY_TURN_RADIO_ON_BY_HASH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BFA4F0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_TRY_TURN_RADIO_ON_BY_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "hash -> bool: identical to AAF5 (DAT_14764e3a0[0] lookup by hash) but sends message kind 1; clublaunchparty calls it with the same hash 0xF77ADCC7 in the other branch; returns whether the object was found"
}
```
