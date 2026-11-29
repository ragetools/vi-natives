---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_VARIANT_GUID_LIST

```c
// 0x8F268E053AB28017
Entity _GET_VARIANT_GUID_LIST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD3600",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_VARIANT_GUID_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> 2-cell array {ptr, count, stride 0x10}: 142b339d0 binary-searches table DAT_1492dff90 (0x510 groups); gamemodes reads 2-cell (Guid) elements; noun unknown, VARIANT only keeps it after the TEXT_MESSAGE names and before _GET_YEAR_FROM_SECONDS"
}
```
