---
ns: MISC
aliases: ["_SET_POOL_CUE_ANGLE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_POOL_CUE_HEADING

```c
// 0x412FBFBBAD843E28
void _SET_POOL_CUE_HEADING(int pool, float heading);
```

## Parameters
* **pool**:
* **heading**:

## Research
```json
{
 "rva": "0x03E91120",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Looks up pool object by handle and stores a float at +0xbd0a4. Script passes (heading mod 360 minus table rotation in degrees), then enables the cue with 0x1447D878C2BBC92C. | third blind reading agrees: _SET_POOL_CUE_HEADING"
}
```
