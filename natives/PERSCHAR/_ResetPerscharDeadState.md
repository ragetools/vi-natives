---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _RESET_PERSCHAR_DEAD_STATE

```c
// 0xD3D194E53D8A2876
void _RESET_PERSCHAR_DEAD_STATE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD5220",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_RESET_PERSCHAR_DEAD_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (perschar handle) -> 144be4300: 140445600 resolves the perschar, its instance +0x40 142857ab0: if state +0xC8 == 6 sets 0 and refreshes (1413b17e0); moneyescort calls it on the player_lucia perschar right after _CREATE_PERSISTENT_CHARACTER; state 6 as dead rests on the health-state map"
}
```
