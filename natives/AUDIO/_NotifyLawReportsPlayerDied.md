---
ns: AUDIO
confidence: rage.tools estimate low
---
## _NOTIFY_LAW_REPORTS_PLAYER_DIED

```c
// 0x6E1B592683AFCE7D
void _NOTIFY_LAW_REPORTS_PLAYER_DIED();
```

## Research
```json
{
 "rva": "0x04BF6E50",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "AUDIO::_NOTIFY_LAW_REPORTS_PLAYER_DIED",
 "estimate_confidence": "low",
 "estimate_evidence": "144c05da0: posts game event 0xDBDD3597 then 142437860(1,0,-1) clears the report queue; sole call right after _SET_PLAYER_STATE_DEAD"
}
```
