---
ns: EVENT
aliases: ["_FIRE_SCRIPT_WORLD_EVENT"]
confidence: rage.tools estimate low
---
## _EMIT_EVENT_WITH_PARAMS_C

```c
// 0xE16D7CEF323886E4
void _EMIT_EVENT_WITH_PARAMS_C(int p0, int p1, int p2, int p3, Entity p4);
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
 "rva": "0x044BDFC0",
 "calls": 10180,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "EVENT::_EMIT_EVENT_WITH_PARAMS_C",
 "estimate_confidence": "low",
 "estimate_evidence": "dispatcher 1444f6d10 with builder 14262c320 (message vtables 1462042c0/146204410, sent via 140bb9650); ~8000 calls pass (eventHash, -1, Hash(\"engaged\") etc., int, _GET_SCRIPT_THREAD_GUID)"
}
```
