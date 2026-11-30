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
 "estimate_evidence": "Takes a message from pool 148568a78, constructs it and posts it through the metrics queue (gated by the 1485687c0 flag that 0x189A returns); called at the end of two shared.cs flows"
}
```
