---
ns: AUDIO
aliases: ["_REGISTER_SCRIPTED_DIALOGUE_BANK"]
confidence: rage.tools estimate low
---
## _REGISTER_SCRIPTED_AUDIO_BANK

```c
// 0x214EBCB20C3E758F
void _REGISTER_SCRIPTED_AUDIO_BANK(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF7AF0",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_REGISTER_SCRIPTED_AUDIO_BANK",
 "estimate_confidence": "low",
 "estimate_evidence": "144c04ab0: unless audio off (147eff158) refcounts or adds a 0x28-byte entry for the hash, def looked up in a sorted table (142f05d40); 0x49243ABE reads its state; paired with 0207 callback; bank noun guessed"
}
```
