---
ns: AUDIO
aliases: ["_REGISTER_SCRIPTED_DIALOGUE_CALLBACK"]
confidence: rage.tools estimate low
---
## _REGISTER_SCRIPTED_AUDIO_CALLBACK

```c
// 0x0207ADBAA8BE3B91
void _REGISTER_SCRIPTED_AUDIO_CALLBACK(Any p0, int p1);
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
 "estimate": "AUDIO::_REGISTER_SCRIPTED_AUDIO_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "144c049e0 builds a 0x20-byte command (vtable 1466e5670, kind 0) with the delegate, hash and current script id and queues it (147efe954); scripts call it next to 214E with Hash(\"fasttravel\")/\"entityinteraction\""
}
```
