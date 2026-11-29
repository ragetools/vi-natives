---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_SCENARIO_POINT_ATTACHED_MODEL

```c
// 0xDA0E3E5D29E9B856
int _GET_SCENARIO_POINT_ATTACHED_MODEL(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445EED0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_GET_SCENARIO_POINT_ATTACHED_MODEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (point) -> hash: 140b70f40 returns +0x54 of the point's attached entity (+0x1c type, +0x20 id via 144f921d0) or the type-5 extension's value from pool DAT_14ab7f6b8; scripts spawn that model at the point coords with 19D2's rotation unless AFE1 gives an item"
}
```
