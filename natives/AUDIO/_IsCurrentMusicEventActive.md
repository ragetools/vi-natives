---
ns: AUDIO
aliases: ["_IS_FRONTEND_AUDIO_MIX_ACTIVE"]
confidence: rage.tools estimate low
---
## _IS_CURRENT_MUSIC_EVENT_ACTIVE

```c
// 0x16F651EFEC6190D0
BOOL _IS_CURRENT_MUSIC_EVENT_ACTIVE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF57D0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_IS_CURRENT_MUSIC_EVENT_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "14211f310 picks the first active of four global audio slots (0x14aaf3d20..ea0) and 140241330 tests the hash in its set; slot contents unread"
}
```
