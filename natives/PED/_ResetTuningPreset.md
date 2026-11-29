---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_TUNING_PRESET

```c
// 0xFE4BBB412D32DD2E
void _RESET_TUNING_PRESET();
```

## Research
```json
{
 "rva": "0x04BD5480",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PED::_RESET_TUNING_PRESET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> 141d6c090 points 0x146dd5860 back at the default record 0x14a9e8a40; 0xB51A selects a record by hash from the sorted 0x88-byte table 0x14a9e8a30 into the same pointer, read by ~25 functions (1408d1ce0.., 142e8b9b0 picks random ints in [+0x54,+0x58]); clubs call it on cleanup; what is tuned is unknown"
}
```
