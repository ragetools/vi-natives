---
ns: MISC
confidence: rage.tools estimate low
---
## _RESET_SPEEDUP_HOLD

```c
// 0xE682DACD61620579
void _RESET_SPEEDUP_HOLD();
```

## Research
```json
{
 "rva": "0x03E8FAD0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_RESET_SPEEDUP_HOLD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> void: 143e972c0 calls 141dc5300(DAT_14a9ec928, category 4, 1429e1110(), {}, 0), removing the category-4 hold that 0x5DE8427DFFAFF878 adds (141dc53d0) in the 7-category hold table (0x0B8F / 0x0A7E use categories 1 / 0); scripts call 5DE8 before SET_TIME_SCALE(5.0) and E682 before SET_TIME_SCALE(1.0); what category 4 suspends is unread"
}
```
