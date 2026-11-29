---
ns: PED
confidence: rage.tools estimate low
---
## _REMOVE_PED_FROM_LEGACY_SYSTEM

```c
// 0x908FD97ABB8ECB62
void _REMOVE_PED_FROM_LEGACY_SYSTEM(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C16290",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_REMOVE_PED_FROM_LEGACY_SYSTEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) empty handler; both callers run it just before DELETE_PED when 0xE77C20FCE7C8AA9F() is set, the same mode in which the 0x9C50 and 0x6C70 stubs replace real calls; nothing names it"
}
```
