---
ns: AUDIO
confidence: rage.tools estimate low
---
## _UNSUBSCRIBE_SCRIPT_AUDIO_BANK_CALLBACK

```c
// 0x3C7EE4BEEE8AD7EC
void _UNSUBSCRIBE_SCRIPT_AUDIO_BANK_CALLBACK(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BFA960",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_UNSUBSCRIBE_SCRIPT_AUDIO_BANK_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: System.Delegate (1 cell) -> 1459a3f60 -> 1459a3f80, the queued removal on the script thread that wave-3 0x8F6C (_UNSUBSCRIBE_AUDIO_BANK_REQUEST_CALLBACK) uses; every call follows 0xFE4F (wave-3 _UNREGISTER_SCRIPT_AUDIO_BANK_REQUEST) with a new delegate; the run from RESTART_SCRIPTED_CONVERSATION is not reliably ordered (packet ordered=false)"
}
```
