---
ns: MISC
aliases: ["_GET_VARIANT_GUID_LIST"]
confidence: rage.tools estimate low
---
## _GET_TRACKED_ACTIVITY_GUIDS

```c
// 0x8F268E053AB28017
Entity _GET_TRACKED_ACTIVITY_GUIDS(int p0);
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
 "estimate": "MISC::_GET_TRACKED_ACTIVITY_GUIDS",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) -> span {ptr, count, stride 0x10} from the hash map DAT_1492dff90 (0x50-byte entries) that 0x42123B tests for presence; gamemodes iterates the 2-cell GUID elements. Noun unknown."
}
```
