---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_OBJECTIVE_COMPLETE

```c
// 0xD247C0815238CA93
void _STAT_OBJECTIVE_COMPLETE(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04464380",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "STATS::_STAT_OBJECTIVE_COMPLETE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, int, int) -> 143330630 (140ca3670) posts a stats message; callers syntheticslab (ao_deal_t_synth, 1, 0) when the third step is done, showroomcontact (ao_show_l_exp, 1, 0)"
}
```
