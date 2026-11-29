---
ns: MISC
confidence: rage.tools estimate low
---
## _COPY_PED_OUTFIT_TO_COLLECTION

```c
// 0xB50C7619AE6B8700
BOOL _COPY_PED_OUTFIT_TO_COLLECTION(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E83710",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_COPY_PED_OUTFIT_TO_COLLECTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: same wrapper as 0x0190 but 141ad8e10 mode 2 (every layer and worn item); call sites copy a tagged ped's look straight into a perschar outfit (_GET_HANDLE_OF_PERSCHAR_OUTFIT) or a fresh _REQUEST_OUTFIT_COLLECTION; sorts after 0x0190 as handler order requires"
}
```
