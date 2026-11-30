---
ns: AUDIO
aliases: ["_UNSUBSCRIBE_AUDIO_BANK_REQUEST_CALLBACK"]
confidence: rage.tools estimate low
---
## _UNSUBSCRIBE_SCRIPT_AUDIO_BANK_REQUEST_CALLBACK

```c
// 0x8F6C949BE6E14A40
void _UNSUBSCRIBE_SCRIPT_AUDIO_BANK_REQUEST_CALLBACK(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BFA9B0",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_UNSUBSCRIBE_SCRIPT_AUDIO_BANK_REQUEST_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "(System.Delegate): 1459a3f80 queues the removal on the script thread (callback 144bfaef0), same code as 3C7E; scripts call it next to 8B89 with the delegate they registered for that request"
}
```
