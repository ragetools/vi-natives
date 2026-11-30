---
ns: AUDIO
aliases: ["_UNREGISTER_SCRIPT_AUDIO_BANK_REQUEST"]
confidence: rage.tools estimate low
---
## _UNREGISTER_SCRIPT_AUDIO_REQUEST

```c
// 0xFE4F0E7CBEA7E1B1
void _UNREGISTER_SCRIPT_AUDIO_REQUEST(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BFA910",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_UNREGISTER_SCRIPT_AUDIO_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash): list DAT_147efe948 (stride 0x28, hash +0x18): decrements the refcount at +0x20 and at 1 unloads the children (vfuncs +0x20/+0x18) and removes the entry; scripts call it at cleanup followed by 3C7E; noun guessed"
}
```
