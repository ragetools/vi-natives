---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_TRACKER_SUPPRESSED

```c
// 0xE315A1D13DBC3C79
void _SET_MISSION_HUD_TRACKER_SUPPRESSED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CE1F0",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_TRACKER_SUPPRESSED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): gated setter -> FUN_142396a90 byte +0x19b, binding +0x120; script mirror f_E8; setting it 1 makes the script clear 0xE0C9, 0xA3F4 and 0x07AD (and the reverse) and swap 0xD54B/0x5CFF interaction flags; meaning guessed"
}
```
