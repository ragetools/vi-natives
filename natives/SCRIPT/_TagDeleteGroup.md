---
ns: SCRIPT
aliases: ["_TAG_DISMISS_GROUP"]
confidence: rage.tools exe-ghidra-consensus
---
## _TAG_DELETE_GROUP

```c
// 0x245E17293069B62F
void _TAG_DELETE_GROUP(Hash list, Hash scope);
```

## Parameters
* **list**:
* **scope**:

## Research
```json
{
 "rva": "0x04466270",
 "calls": 555,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "144477d50 -> 142a1d5f0: 142a1cc10(mgr, list, scope) finds the list record and runs the 0xC181 core on every member: the group form of 0xC181, same shape as _TAG_RELEASE_GROUP. Scripts pass (list, 'global'/'intro'). | blind second reading: _TAG_DELETE_GROUP"
}
```
