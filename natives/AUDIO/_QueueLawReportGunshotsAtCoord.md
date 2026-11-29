---
ns: AUDIO
confidence: rage.tools estimate low
---
## _QUEUE_LAW_REPORT_GUNSHOTS_AT_COORD

```c
// 0x6BB578E4FC89D874
BOOL _QUEUE_LAW_REPORT_GUNSHOTS_AT_COORD(Vector3 p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF7750",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "AUDIO::_QUEUE_LAW_REPORT_GUNSHOTS_AT_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (coords) -> bool: non-zero vector -> 14246bf40 report -> 140365c60; scripts call it with the player's coords right after LAW._REPORT_CRIME and before _SET_CUSTOM_LAW_DISPATCH_RESPONSE; 'gunshots' is a guess"
}
```
