---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_OR_ADD_LINKED_RESOURCE

```c
// 0x3810B937A8A573E0
BOOL _TAG_GET_OR_ADD_LINKED_RESOURCE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04466E20",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_GET_OR_ADD_LINKED_RESOURCE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (tag, scope) -> bool: 144475170 -> 142a021d0, find-or-add on the scope list that 142a027d0 reads (+0x250); scripts call it per tag of _TAG_GET_HASHES_OF_LIST_IN_SCOPE_WITH_FILTER, then 0x9490(tag), and later free 0x9490's resource with 0xAD5D; type word unidentified"
}
```
