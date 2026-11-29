---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_TRACKER_SIGNAL_LEVEL

```c
// 0x2BD60A8B614B9930
void _SET_MISSION_HUD_TRACKER_SIGNAL_LEVEL(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CE1A0",
 "calls": 17,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_TRACKER_SIGNAL_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int 0..3): gated setter -> FUN_142396290 writes int +0x180 (binding +0x28) and bool +0x18c = value!=0 (binding +0x30); scripts compute a 0..3 level, then 0x59C0(level>0) and 0x878D(value for that level), icon hash 0x32332D59 via 0xBE8B; meaning guessed"
}
```
