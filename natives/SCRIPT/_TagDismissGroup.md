---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_DISMISS_GROUP

```c
// 0x245E17293069B62F
void _TAG_DISMISS_GROUP(unsigned int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04466270",
 "calls": 555,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "SCRIPT::_TAG_DISMISS_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 144477d50 -> 142a1d5f0: 142a1cc10(mgr, list, scope) finds the list record and runs 141cfc8e0 (the 0xC181 core) on every member: the same shape as shipped _TAG_RELEASE_GROUP (142a1cc10 + 0x4709's core per member), so renamed to the _GROUP form; the verb is 0xC181's and stays a guess"
}
```
