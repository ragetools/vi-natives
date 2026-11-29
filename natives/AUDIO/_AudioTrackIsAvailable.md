---
ns: AUDIO
confidence: rage.tools estimate low
---
## _AUDIO_TRACK_IS_AVAILABLE

```c
// 0xEE566962A01B2640
BOOL _AUDIO_TRACK_IS_AVAILABLE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF2660",
 "calls": 19,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_AUDIO_TRACK_IS_AVAILABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> bool: FUN_144c0e630 returns false when table DAT_14a9ecac8 is full, else looks the hash up in map DAT_14a9eca78/68 (12-byte entries) and returns FUN_1404fff40(&DAT_14a9ec9e8, slot); scripts gate on it with hashes such as 0x1B9AED64; subsystem unknown; bracket 0x6ECB < x < CANCEL_ALL_POLICE_REPORTS"
}
```
