---
ns: STATS
confidence: rage.tools estimate low
---
## _STATS_DEACTIVATE_GAME_MODE

```c
// 0x382F441F14BAC41F
void _STATS_DEACTIVATE_GAME_MODE(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04464890",
 "calls": 14,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_STATS_DEACTIVATE_GAME_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143314760: same service 0x14a922f98 sub-object, vfunc +0x20 (A038 uses +0x18); scripts call it with story000 on entering an arcade game and with the arcade hashes on leaving; pair of 0xA038"
}
```
