---
ns: PLAYER
confidence: rage.tools estimate low
---
## _UNFLAG_ALL_SCRIPT_ACTIVITY

```c
// 0xEEBFB3D7E307FE5E
void _UNFLAG_ALL_SCRIPT_ACTIVITY();
```

## Research
```json
{
 "rva": "0x0450A500",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_UNFLAG_ALL_SCRIPT_ACTIVITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> FUN_14450d350 -> FUN_142b315a0: FUN_1419b3f20(0x61804A0B) looks the hash up in table 0x14abcc548 and signals singleton FUN_140a54d90; shared calls it on cleanup when a check fails; hash unresolved; placeholder that sorts after 0x6FB9"
}
```
