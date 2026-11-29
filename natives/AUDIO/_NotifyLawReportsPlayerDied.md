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
 "estimate_evidence": "confidence:low: 0 args -> 14243cf00: posts game event 0xDBDD3597 (140bb6790 on DAT_14ab43450) then 142437860(1,0,-1) clears the report queue; one call in the other end-of-life branch (func_04D623, after 5F64 when wanted); 'died' is a guess; sorts after 37C2"
}
```
