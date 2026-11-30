---
ns: POPULATION
confidence: rage.tools exe-ghidra-medium
---
## _ENABLE_AMBIENT_POPULATION_TYPE

```c
// 0xBEF170AE2373F20A
void _ENABLE_AMBIENT_POPULATION_TYPE(BOOL toggle, int type);
```

## Parameters
* **toggle**:
* **type**:

## Research
```json
{
 "rva": "0x044FE620",
 "calls": 119,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(bool, type 0..3): writes one of four global enable bytes 0x146D31B5C..5F and on true clears the pending byte 0x149E2566C+type that 0x7AF7 sets; scripts disable type 0 with aircraft model suppression and re-enable on exit",
 "estimate": "POPULATION::_ENABLE_AMBIENT_POPULATION_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool, type 0..3): sets one of four global enable bytes DAT_146d31b5c..5f and clears its pending flag; sorts in DISABLE_PLAYER_INTERACTIVE_FOCUS_PRESET..ENABLE_AMBIENT_ROAD_POPULATION; no new evidence"
}
```
