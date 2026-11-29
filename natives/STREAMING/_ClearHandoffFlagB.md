---
ns: STREAMING
confidence: rage.tools estimate low
---
## _CLEAR_HANDOFF_FLAG_B

```c
// 0x4820097651A478B6
void _CLEAR_HANDOFF_FLAG_B();
```

## Research
```json
{
 "rva": "0x0445CBF0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STREAMING::_CLEAR_HANDOFF_FLAG_B",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): switch in progress and 0x1476d4c38 set -> clears bit 2 of 0x1476d4c40 (14265bea0); story000 next to IS_PLAYER_SWITCH_IN_PROGRESS"
}
```
