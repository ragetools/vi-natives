---
ns: STATS
confidence: rage.tools estimate low
---
## _STATS_TRACKING_END

```c
// 0x16F835B4613DC2DA
void _STATS_TRACKING_END(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04464A00",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STATS::_STATS_TRACKING_END",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, x) -> 143334950(a, b, 0), shared with 0xF964E54E; 0x7CCF4161 calls it when local_4.f_C == 0, else 0xF964E54E"
}
```
