---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _EMIT_EVENT_TO_THREAD

```c
// 0x55339FB1850FFF68
void _EMIT_EVENT_TO_THREAD(int p0, int p1, int p2, int p3, Entity p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x044BDF50",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "SCRIPT::_EMIT_EVENT_TO_THREAD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (event hash, -1, int, -1, 2-cell id); 1444f6e40 = 1444f6d10(callback 140a28730, ...); shared passes 0xE9427E32 with an id from 0xAAD84E6D43647EEB; sorts after 0x926CFE74D7BCB3C4"
}
```
