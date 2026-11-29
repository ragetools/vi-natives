---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_DRONE_RACE_HUB_VISITED

```c
// 0x9153EDBE7629FB58
void _STAT_DRONE_RACE_HUB_VISITED(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044635E0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_STAT_DRONE_RACE_HUB_VISITED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int) -> 143330ac0 posts one-int stats message type 0xd4 (pool 0x148568a78, ctor 14332e760, submit 141158ad0 to service 0x14a922f98); only caller droneracinghub with Method_97(hub) when the hub flags are set; next message 0xd5 is 0x5EE48C3A (dronerace)"
}
```
