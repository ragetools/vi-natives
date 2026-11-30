---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _REGISTER_INTERACTION_ON_TRIGGERED

```c
// 0x19FD7C058006B8CD
void _REGISTER_INTERACTION_ON_TRIGGERED(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04504EA0",
 "calls": 2283,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(interaction handle, delegate): FUN_141834ae0 resolves class 0xd5cbb7e8 and FUN_141834b50 stores the script callback on it; scripts pass new Delegate(obj, func) right after fetching a child with 0xE6BEECFB/0xA484B343; trigger wording is a guess, sorts after REGISTER_INTERACTION_GROUP"
}
```
