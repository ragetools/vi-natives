---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ENABLE_AMBIENT_PLAYER_STATE

```c
// 0x1AAE83F90616AE5E
void _ENABLE_AMBIENT_PLAYER_STATE();
```

## Research
```json
{
 "rva": "0x0445D400",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_ENABLE_AMBIENT_PLAYER_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): 1441af900(1) sets bit 0 of DAT_14a94add0 and resets 1414bbd40; pair of 0x523FF6AA (D < E keeps the order)"
}
```
