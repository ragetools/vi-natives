---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _GET_MANAGED_PLAYER_SWITCH_STATE

```c
// 0xCED1E23992A1AA21
int _GET_MANAGED_PLAYER_SWITCH_STATE();
```

## Return value

## Research
```json
{
 "rva": "0x0445E170",
 "calls": 21,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "UNKNOWN::_GET_MANAGED_PLAYER_SWITCH_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> int at 1476d4cac = switch-type-4 manager (1476d4c00) +0xac; scripts compare it with 7 after 05E8; type 4 is the manager 05E8/4820/CDF4 clear flags on; sorts after GET_IDEAL_PLAYER_SWITCH_TYPE"
}
```
