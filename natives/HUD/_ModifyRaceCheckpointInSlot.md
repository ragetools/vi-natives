---
ns: HUD
confidence: rage.tools estimate low
---
## _MODIFY_RACE_CHECKPOINT_IN_SLOT

```c
// 0xF328ABEBE20D5E19
BOOL _MODIFY_RACE_CHECKPOINT_IN_SLOT(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0F750",
 "calls": 33,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "HUD::_MODIFY_RACE_CHECKPOINT_IN_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (slot, boxed script value) -> bool: accepts four script value types (type hashes 0x162AB601, 0x6591D42C, 0x90BC01C4, 0x81A2BEA2 prefixes) and forwards field [1] to 142d0f010(DAT_149aa53b0, slot); same manager as 0x4D28 (142d0f6c0/142d0f610); racing programs, cw BLIP_ADD_MODIFIER; noun is a guess; bracket IS_TRACKED_POINT_VISIBLE.._NUM_PIXELS_VISIBLE_AT_TRACKED_POINT"
}
```
