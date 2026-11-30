---
ns: MISC
confidence: rage.tools exe-ghidra-medium
---
## _SET_OVERRIDE_BEAUFORT_SCALE

```c
// 0x077EC09603F21411
void _SET_OVERRIDE_BEAUFORT_SCALE(int level, BOOL toggle);
```

## Parameters
* **level**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A8C360",
 "calls": 23,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Accepts -1..12 (Beaufort wind range): -1 clears override flag, else stores (float)level as active override and recomputes wind direction/speed (atan2, 2*pi wrap); scripts set 0/2/-1 per cutscene/boat chase.",
 "estimate": "MISC::_SET_OVERRIDE_BEAUFORT_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int level,bool): accepts -1..12; 142e799e0 sets DAT_14a9228f0 active / +0x8f4 = (float)level, +0x8f1 = bool, -1 clears; getter 1409cb1a0 returns the override clamped to [0,12.0] instead of the weather bank value, a second getter returns 100.0 while active; recomputed by 142e78890; used in boat/sea scripts; wind or sea state not decided"
}
```
