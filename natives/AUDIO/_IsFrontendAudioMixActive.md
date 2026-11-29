---
ns: AUDIO
confidence: rage.tools estimate low
---
## _IS_FRONTEND_AUDIO_MIX_ACTIVE

```c
// 0x16F651EFEC6190D0
BOOL _IS_FRONTEND_AUDIO_MIX_ACTIVE(int p0);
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
 "estimate": "AUDIO::_IS_FRONTEND_AUDIO_MIX_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> bool: FUN_14211f310 picks the first active of four global slots (0x14aaf3d20..ea0) and FUN_140241330 tests the hash in its set; what the slots hold is unread"
}
```
