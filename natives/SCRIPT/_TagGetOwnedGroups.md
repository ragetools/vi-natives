---
ns: SCRIPT
confidence: rage.tools exe-ghidra-adjudicated
---
## _TAG_GET_OWNED_GROUPS

```c
// 0xA6519DD076800888
Any _TAG_GET_OWNED_GROUPS();
```

## Return value

## Research
```json
{
 "rva": "0x04467310",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 2,
 "evidence": "() -> span: 142a1ddc0 finds the current script's record and returns its array {ptr,count}; the one script calls _TAG_RELEASE_GROUP on each entry. Sorts before 0xA7C8 (_TAG_GET_OWNED_SCOPES). | adjudicated (A)"
}
```
