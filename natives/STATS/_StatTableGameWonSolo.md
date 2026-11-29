---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_TABLE_GAME_WON_SOLO

```c
// 0x23F90D5DC9C26249
void _STAT_TABLE_GAME_WON_SOLO(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04464690",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_STAT_TABLE_GAME_WON_SOLO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> 143334410 with fixed flags (1,0,0,1,0): message 0xbb as 0xC42F5B30; caller only when mode is solo 0x5C3F6CAF and p1 == 0x69744F73"
}
```
