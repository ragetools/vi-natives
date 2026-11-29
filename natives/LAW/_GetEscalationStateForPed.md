---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_ESCALATION_STATE_FOR_PED

```c
// 0x336FF3B161B9577A
int _GET_ESCALATION_STATE_FOR_PED(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E85610",
 "calls": 181,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "LAW::_GET_ESCALATION_STATE_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: kept: ped law slot -> incident record (pool 0x14a02ceb8) -> state +0xb22c; bracket _GET_EQUIPPED_OUTFIT_FOR_PED..GET_FRAME_COUNT; state meaning and word unknown"
}
```
