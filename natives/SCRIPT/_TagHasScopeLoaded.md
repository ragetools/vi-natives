---
ns: SCRIPT
confidence: rage.tools estimate medium
---
## _TAG_HAS_SCOPE_LOADED

```c
// 0x13EDF6655820CE6F
BOOL _TAG_HAS_SCOPE_LOADED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04467EC0",
 "calls": 44,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_HAS_SCOPE_LOADED",
 "estimate_confidence": "medium",
 "estimate_evidence": "order: core 1418262a0->141826440 finds the (scope hash, current script) entry in TAG map +0x130f8 and returns entry+0x34 == 3 (the state 141bf5360 also treats as loaded); call sites gate on it before using a scope built by the same script (0x21CA898C, 0xB9FD3598); sorts in (TAG_GET_WEAPON_PICKUP, TAG_IS_REGISTERED)"
}
```
