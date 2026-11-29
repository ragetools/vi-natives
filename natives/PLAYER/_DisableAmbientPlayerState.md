---
ns: PLAYER
confidence: rage.tools estimate low
---
## _DISABLE_AMBIENT_PLAYER_STATE

```c
// 0x523FF6AA89343261
void _DISABLE_AMBIENT_PLAYER_STATE();
```

## Research
```json
{
 "rva": "0x0445D2C0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_DISABLE_AMBIENT_PLAYER_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): 1441af900(0) clears bit 0 of DAT_14a94add0 and resets the state 1414bbd40; pair of 0x1AAE83F9 (the same call with 1); the noun is unknown"
}
```
