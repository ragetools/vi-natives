---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_NUM_SOCIAL_FEEDS

```c
// 0x2C36CA707D7F4C8F
int _GET_NUM_SOCIAL_FEEDS();
```

## Return value

## Research
```json
{
 "rva": "0x03CD2850",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_NUM_SOCIAL_FEEDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> int: DAT_1492dfb90 [0]; used as the size of the script array whose entries are later re-validated with 0xCF39 (the dfb90 group lookup), so a group count; sorts before 0xE03A"
}
```
