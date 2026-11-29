---
ns: DECORATOR
confidence: rage.tools estimate low
---
## _DECOR_INIT_FOR_THIS_SCRIPT

```c
// 0x59921BFD86FE1993
void _DECOR_INIT_FOR_THIS_SCRIPT();
```

## Research
```json
{
 "rva": "0x03CDA550",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "DECORATOR::_DECOR_INIT_FOR_THIS_SCRIPT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): 0x1457681b0 creates singleton 0x1492e0478 on first use (0x145768260) and registers callbacks (0x145769070, 0x1401167b0) for the current thread type registry (thread +0x270); one call at the top of a gamemodes function; bracket _DECOR_GET_STRING..DECOR_IS_REGISTERED_AS_TYPE; that it is a decorator object is not shown"
}
```
