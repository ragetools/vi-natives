---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _TRIGGER_PERSCHAR_STATE

```c
// 0xB21EAEECFFE1B337
void _TRIGGER_PERSCHAR_STATE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E92970",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_TRIGGER_PERSCHAR_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (character hash, state 1..4): thunk_FUN_1427c8c00 (perschar code region, decompile halts); scripts pass 2 or 3 by distance thresholds 10 / 25 and player_lucia; meaning unknown; between SUPPRESS_* and _UNPAUSE_SCRIPT_TIMER (NETWORK_SET_SCRIPT_IS_SAFE_FOR_NETWORK_GAME is misordered)"
}
```
