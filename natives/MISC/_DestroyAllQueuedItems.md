---
ns: MISC
confidence: rage.tools estimate low
---
## _DESTROY_ALL_QUEUED_ITEMS

```c
// 0xF59D5BEF7D6BF7CB
void _DESTROY_ALL_QUEUED_ITEMS();
```

## Research
```json
{
 "rva": "0x0445D280",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_DESTROY_ALL_QUEUED_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): 1433352d0 walks the list DAT_148568a78 (+0xc/+0x10 counts, +0x20 data); after _DELETE_SCENARIO_POINT and before the 0x523F/0x1AAE pair"
}
```
