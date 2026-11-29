---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_MILESTONE_REACHED

```c
// 0xAC5A626F2003C20A
void _STAT_MILESTONE_REACHED(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04464260",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_STAT_MILESTONE_REACHED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> 1418d6910 -> 143325a30 posts a one-int stats message (vtable 0x1463ee3c0); robbergetvehicle calls it with 0xCF7BBF34 as it starts an anim scene"
}
```
