---
ns: STATS
confidence: rage.tools estimate low
---
## _PASS_STAT_EVENT

```c
// 0x76FBA45596FE5776
void _PASS_STAT_EVENT();
```

## Research
```json
{
 "rva": "0x04460AB0",
 "calls": 4,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STATS::_PASS_STAT_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): 143335210 takes a message from pool 0x148568a78 and constructs it (14332e4f0), the same pool the STAT event natives 0x0966/0xE5F4/0x0219 post through; called at the end of two shared.cs flows; bracket OVERRIDE_..PED_HAS_USE_SCENARIO_TASK forces O/P, words invented"
}
```
