---
ns: AUDIO
confidence: rage.tools estimate low
---
## _REGISTER_SCRIPTED_DIALOGUE_CALLBACK

```c
// 0x0207ADBAA8BE3B91
void _REGISTER_SCRIPTED_DIALOGUE_CALLBACK(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF7B40",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "AUDIO::_REGISTER_SCRIPTED_DIALOGUE_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Delegate, hash): allocates a 0x20-byte command (vtable 1466e5670) with the hash and the current script id and appends it to DAT_147efe954/958 (142f71d50); used next to 214E with related hashes; sorts after 214E"
}
```
