---
ns: AUDIO
confidence: rage.tools estimate low
---
## _UNREGISTER_SCRIPT_AUDIO_BANK_REQUEST

```c
// 0xFE4F0E7CBEA7E1B1
void _UNREGISTER_SCRIPT_AUDIO_BANK_REQUEST(int p0);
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
 "estimate": "AUDIO::_UNREGISTER_SCRIPT_AUDIO_BANK_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: hash -> list DAT_147efe948 (stride 0x28, hash +0x18): refcount +0x20 decremented, at 1 the children are unloaded (vfunc +0x20/+0x18); counterpart of register 0x214E (0x4bf7af0 via 142f05be0), callbacks 0x0207/0x3C7E, status 0x4924 (after IS_RADIO_RETUNING, noun starts with S); sorts after the 0x8B89 kind"
}
```
