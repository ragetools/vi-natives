---
ns: SCRIPT
aliases: ["_0x6D452DECAA3BF48A"]
confidence: rage.tools exe-ghidra-official
---
## BG_GET_LAUNCH_PARAM_VALUE

```c
// 0x6D452DECAA3BF48A
int BG_GET_LAUNCH_PARAM_VALUE(int scriptIndex, Hash p1);
```

## Parameters
* **scriptIndex**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF2440",
 "calls": 0,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Same lookup as BG_DOES_LAUNCH_PARAM_EXIST, returns the param's int value (+8) when its type bits are 0, else 0"
}
```
