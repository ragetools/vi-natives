---
ns: AUDIO
aliases: ["_UNSUBSCRIBE_SCRIPT_AUDIO_BANK_CALLBACK"]
confidence: rage.tools estimate low
---
## _UNSUBSCRIBE_SCRIPT_AUDIO_CALLBACK

```c
// 0x3C7EE4BEEE8AD7EC
void _UNSUBSCRIBE_SCRIPT_AUDIO_CALLBACK(Any p0);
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
 "estimate": "AUDIO::_UNSUBSCRIBE_SCRIPT_AUDIO_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "(System.Delegate): 1459a3f80 queues the delegate's removal on the script thread (callback 144bfaef0); every call follows FE4F with the delegate earlier registered; code identical to 8F6C"
}
```
