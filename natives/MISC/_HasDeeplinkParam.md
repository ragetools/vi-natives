---
ns: MISC
confidence: rage.tools estimate low
---
## _HAS_DEEPLINK_PARAM

```c
// 0x2CA5AF396475846F
BOOL _HAS_DEEPLINK_PARAM(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD3840",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_HAS_DEEPLINK_PARAM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> bool: if singleton DAT_147bb4f18 [0] is set, 142930260(*[0], hash); shared.cs tries it before 0x382121B2 / 0x9887 (typed (hash,&out) lookups on the same object), so a parameter query of the active launch request; DEEPLINK is a guess for that singleton"
}
```
