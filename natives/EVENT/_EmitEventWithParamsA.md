---
ns: EVENT
aliases: ["_EMIT_EVENT_TO_TARGET"]
confidence: rage.tools estimate low
---
## _EMIT_EVENT_WITH_PARAMS_A

```c
// 0x926CFE74D7BCB3C4
void _EMIT_EVENT_WITH_PARAMS_A(int p0, int p1, int p2, int p3, Entity p4);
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
 "rva": "0x044BDEE0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "EVENT::_EMIT_EVENT_WITH_PARAMS_A",
 "estimate_confidence": "low",
 "estimate_evidence": "shared dispatcher 1444f6d10 with builder 142632150; -1 marks absent optional fields, the 2-cell id is optional; same family as 0xE16D7CEF323886E4; one shared.cs call"
}
```
