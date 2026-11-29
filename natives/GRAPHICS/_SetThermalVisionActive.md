---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_THERMAL_VISION_ACTIVE

```c
// 0xC9A1158E603136A2
void _SET_THERMAL_VISION_ACTIVE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C164E0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_THERMAL_VISION_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (BOOL) -> 143c236b0: starts (140b2cb00, the _PLAY_POSTFX core) or stops (142910600) postfx 0x26b87dac at priority 0x14 and stores render flag DAT_148528160, one of the vision-mode bytes 0x148528160..66 read together by 140633770 / 14329d660 (0x148528162 belongs to DISABLE_ENTITYMASK); 0x0B15CA92A2856813 tests postfx 0x26b87dac; the mode itself is not identified"
}
```
