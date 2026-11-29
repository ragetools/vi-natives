---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_SET_MODEL_HIDE

```c
// 0x0570E526EFE38435
BOOL _TAG_SET_MODEL_HIDE(unsigned int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04468560",
 "calls": 25,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_SET_MODEL_HIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 142a100c0: creates/updates a named record of type 0x28F3CEB4 (joaat \"modelhide\" by a two-word search, unconfirmed) from (name, hash), returns slot != -1; called in batches of (name, hash) pairs right after TAG_REGISTER_PROP, followed by the volume twin below"
}
```
