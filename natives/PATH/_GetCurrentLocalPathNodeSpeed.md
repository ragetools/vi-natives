---
ns: PATH
aliases: ["_GET_CURRENT_PATH_NODE_SPEED"]
confidence: rage.tools estimate low
---
## _GET_CURRENT_LOCAL_PATH_NODE_SPEED

```c
// 0x9DD1D317E14F1501
BOOL _GET_CURRENT_LOCAL_PATH_NODE_SPEED(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FEEA0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PATH::_GET_CURRENT_LOCAL_PATH_NODE_SPEED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144519cb0 takes the node address in global DAT_14a15e2a0 (region low 16 bits < 0x12C0, index high), region DAT_14a9e88c0+0xC30, stride 0x34, writes byte +0x2B to out and returns true; story script tests value <= 1"
}
```
