---
ns: EVENT
aliases: ["_EMIT_EVENT_TO_THREAD"]
confidence: rage.tools estimate low
---
## _EMIT_EVENT_WITH_PARAMS_B

```c
// 0x55339FB1850FFF68
void _EMIT_EVENT_WITH_PARAMS_B(int p0, int p1, int p2, int p3, Entity p4);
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
 "estimate": "EVENT::_EMIT_EVENT_WITH_PARAMS_B",
 "estimate_confidence": "low",
 "estimate_evidence": "shared dispatcher 1444f6d10 with builder 140a28730; shared.cs passes event 0xE9427E32 with an inventory item GUID as the 2-cell id"
}
```
