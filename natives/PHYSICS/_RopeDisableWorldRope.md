---
ns: PHYSICS
confidence: rage.tools exe-ghidra-consensus-3
---
## _ROPE_DISABLE_WORLD_ROPE

```c
// 0x450A1E803F60E50E
void _ROPE_DISABLE_WORLD_ROPE(int ropeHash);
```

## Parameters
* **ropeHash**:

## Research
```json
{
 "rva": "0x04461640",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "On the global rope manager *14ab6c900 finds the group of that hash (142e7cc60) and calls 142e7c050(rope,0,0) on each; compoundkoltstashhouse disables the same hashes (0xF2FBC554, 0x83F4BCD4) that 0x1B66 enables | third blind reading agrees: _ROPE_DISABLE_SET"
}
```
