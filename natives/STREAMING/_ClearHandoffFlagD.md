---
ns: STREAMING
confidence: rage.tools estimate low
---
## _CLEAR_HANDOFF_FLAG_D

```c
// 0x444D4E68C11F28C9
void _CLEAR_HANDOFF_FLAG_D();
```

## Research
```json
{
 "rva": "0x0445CC70",
 "calls": 6,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STREAMING::_CLEAR_HANDOFF_FLAG_D",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): switch in progress -> clears bit 0x20 of 0x1476d4a90; story000 next to IS_PLAYER_SWITCH_IN_PROGRESS"
}
```
