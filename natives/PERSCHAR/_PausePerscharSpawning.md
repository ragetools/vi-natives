---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _PAUSE_PERSCHAR_SPAWNING

```c
// 0x5B6ECB8753541626
void _PAUSE_PERSCHAR_SPAWNING(Hash p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD2C30",
 "calls": 82,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PERSCHAR::_PAUSE_PERSCHAR_SPAWNING",
 "estimate_confidence": "low",
 "estimate_evidence": "Perschar info by hash -> sets flag +0x1a2 = 1 recursively over children (+0x130/+0x138), with no release of the ped. Scripts pass names (dunk, vicki) and call it with _DISABLE_PERSISTENT_CHARACTER and _FORCE_DESPAWN_PERSCHAR."
}
```
