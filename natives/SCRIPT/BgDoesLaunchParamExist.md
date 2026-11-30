---
ns: SCRIPT
aliases: ["_0xC8579021B51E200C"]
confidence: rage.tools exe-ghidra-official
---
## BG_DOES_LAUNCH_PARAM_EXIST

```c
// 0xC8579021B51E200C
BOOL BG_DOES_LAUNCH_PARAM_EXIST(int scriptIndex, Hash p1);
```

## Parameters
* **scriptIndex**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF2390",
 "calls": 0,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Gets BG script entry by index from manager 0x14aae3b18 (+0x38 array, count +0x138) and returns whether vfunc +0x50 finds the param; GTA V signature"
}
```
