---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _UNREGISTER_DOOR_OPEN_RATIO_HANDLER

```c
// 0x7D23A5EF4A67E1DF
void _UNREGISTER_DOOR_OPEN_RATIO_HANDLER(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD9DB0",
 "calls": 41,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(64-bit door id): 0x142c16740 -> 0x140becc00 removes the entry from list DAT_147c22a10 that adder 0x313A665390F9BECD fills; fired by FUN_142c16750 from FUN_142c18320 with door +0xe6/+0xea half floats (open ratio), and a script delegate of 313A tests abs(p5)-1 < 0.2 (fully open)"
}
```
