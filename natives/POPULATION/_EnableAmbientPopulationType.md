---
ns: POPULATION
confidence: rage.tools estimate low
---
## _ENABLE_AMBIENT_POPULATION_TYPE

```c
// 0xBEF170AE2373F20A
void _ENABLE_AMBIENT_POPULATION_TYPE(BOOL p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044FE620",
 "calls": 119,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "POPULATION::_ENABLE_AMBIENT_POPULATION_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool, type 0..3): sets one of four global enable bytes DAT_146d31b5c..5f and clears its pending flag; sorts in DISABLE_PLAYER_INTERACTIVE_FOCUS_PRESET..ENABLE_AMBIENT_ROAD_POPULATION; no new evidence"
}
```
