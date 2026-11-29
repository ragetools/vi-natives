---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_TRACKER_METER_VISIBLE

```c
// 0x59C0A44CFA888289
void _SET_MISSION_HUD_TRACKER_METER_VISIBLE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CE010",
 "calls": 23,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_TRACKER_METER_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): gated setter -> FUN_1423963c0 byte +0x18b, binding +0x48; scripts pass (level > 0) where the 0..3 level goes to 0x2BD6, and set it 1 when 0x606094A750936A9A() is 0; meaning guessed"
}
```
