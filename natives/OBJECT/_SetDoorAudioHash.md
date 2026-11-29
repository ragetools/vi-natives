---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_DOOR_AUDIO_HASH

```c
// 0x0D3F1ADC72DBF7CB
void _SET_DOOR_AUDIO_HASH(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD6CB0",
 "calls": 38,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_DOOR_AUDIO_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: door id (FUN_1417ca600), hash -> FUN_1413906e0 looks the hash up in table 0x147c22950 (beside the door map), FUN_1412b5bb0 stores the result byte at record +0x105 and pushes it to the door component; literals 0x40329914, 0xC081E587; what the table holds is not read"
}
```
