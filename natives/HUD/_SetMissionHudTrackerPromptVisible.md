---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_TRACKER_PROMPT_VISIBLE

```c
// 0xFACDF60F3AFA851B
void _SET_MISSION_HUD_TRACKER_PROMPT_VISIBLE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CE100",
 "calls": 26,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_TRACKER_PROMPT_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): gated setter (EDX=0) -> FUN_142396340 byte +0x18a, binding +0x38; its getter is 0x606094A750936A9A (1422de720 reads obj+0x192 = this byte) and scripts set it 1 when that getter returns 0; meaning guessed"
}
```
