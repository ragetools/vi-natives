---
ns: SCRIPT
confidence: rage.tools exe-ghidra-medium
---
## _TAG_GET_SCOPE_HASHES_WITH_FILTER

```c
// 0x99933F39324E25B7
Any _TAG_GET_SCOPE_HASHES_WITH_FILTER(int scope, Any filter0, Any filter1, Any filter2, Any filter3);
```

## Parameters
* **scope**:
* **filter0**:
* **filter1**:
* **filter2**:
* **filter3**:

## Return value

## Research
```json
{
 "rva": "0x04467850",
 "calls": 61,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "(scope, 4-cell filter holding a label hash array e.g. ClearArea) -> managed array of tag hashes via 141c8d2d0 + 1417b90d0 (shared with _TAG_GET_HASHES_OF_LIST_IN_SCOPE_WITH_FILTER); scripts loop it.",
 "estimate": "SCRIPT::_TAG_GET_SCOPE_HASHES_WITH_FILTER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (scope, 4-cell filter holding a hash array) -> 141c8cf00 -> 141c8d2d0 + 1417b90d0: managed array of tag hashes; scripts loop it into _TAG_GET_VOLUME_DATA(tag, scope, &v) then _CREATE_VOLUME_BY_HASH; between SCENARIO_POINT and SCOPE_INDEX"
}
```
