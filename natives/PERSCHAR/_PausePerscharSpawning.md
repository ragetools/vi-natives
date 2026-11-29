---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _PAUSE_PERSCHAR_SPAWNING

```c
// 0x5B6ECB8753541626
void _PAUSE_PERSCHAR_SPAWNING(unsigned int p0);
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
 "estimate_evidence": "confidence:low: perschar name hash (kenton, raul, wyman...) -> FUN_144fcd1c0 record -> FUN_14285b9c0(rec, 1): sets record+0x1a2 = 1 recursively over children (+0x130/+0x138); 0xBF1073DBCB86FCB9 (0x4bc67f0) sets it back to 0; scripts call it after _FORCE_DESPAWN_PERSCHAR at setup and the other at cleanup"
}
```
