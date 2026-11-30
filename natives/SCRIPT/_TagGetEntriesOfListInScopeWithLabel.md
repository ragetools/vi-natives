---
ns: SCRIPT
confidence: rage.tools exe-ghidra-consensus-3
---
## _TAG_GET_ENTRIES_OF_LIST_IN_SCOPE_WITH_LABEL

```c
// 0x31CF9DDB420738AB
Any _TAG_GET_ENTRIES_OF_LIST_IN_SCOPE_WITH_LABEL(int label, int list, Hash scope);
```

## Parameters
* **label**:
* **list**:
* **scope**:

## Return value

## Research
```json
{
 "rva": "0x044666E0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(label,list,scope) -> array: iterates the list in scope (shared with _TAG_GET_HASHES_OF_LIST_IN_SCOPE_WITH_FILTER) keeping tags for which the label test 142a1d660 holds; script checks .Length. | third blind reading agrees: _TAG_GET_ENTRIES_OF_LIST_IN_SCOPE_WITH_FILTER"
}
```
