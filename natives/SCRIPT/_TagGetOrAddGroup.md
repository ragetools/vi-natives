---
ns: SCRIPT
aliases: ["_TAG_GET_OR_ADD_LINKED_RESOURCE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TAG_GET_OR_ADD_GROUP

```c
// 0x3810B937A8A573E0
BOOL _TAG_GET_OR_ADD_GROUP(int tag, int group);
```

## Parameters
* **tag**:
* **group**:

## Return value

## Research
```json
{
 "rva": "0x04466E20",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(item, p1) bool used as a filter; on true the item hash is collected. Shares the get-or-add helpers. Noun is a guess. | third blind reading agrees: _TAG_GET_OR_ADD_ITEM"
}
```
