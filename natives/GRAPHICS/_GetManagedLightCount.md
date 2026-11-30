---
ns: GRAPHICS
aliases: ["GET_NPC_TAG_PRIORITY_COUNT"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _GET_MANAGED_LIGHT_COUNT

```c
// 0x5C24185C34EB3087
int _GET_MANAGED_LIGHT_COUNT();
```

## Return value

## Research
```json
{
 "rva": "0x04500150",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "FUN_1445177c0 counts light records (count DAT_14a02d000+0x24, stride 0x90) whose byte +0x7F is 0; gamemodes allows adding another light only while it is < 5 | adjudicated (A)"
}
```
