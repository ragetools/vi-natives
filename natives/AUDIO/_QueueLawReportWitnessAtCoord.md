---
ns: AUDIO
confidence: rage.tools estimate low
---
## _QUEUE_LAW_REPORT_WITNESS_AT_COORD

```c
// 0xF625BBF071B1E61D
BOOL _QUEUE_LAW_REPORT_WITNESS_AT_COORD(Ped p0, Vector3 p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04BF7950",
 "calls": 2,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "AUDIO::_QUEUE_LAW_REPORT_WITNESS_AT_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped, coords, hash, type 1..6) -> 144c04b70 switches on type to report builders (type 6 adds weather), returns bool; scripts pass the player and his coords and test the result; 'witness' is a guess"
}
```
