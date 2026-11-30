---
ns: MISC
aliases: ["_SET_POOL_CUE_SPIN"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_POOL_CUE_STRIKE_OFFSET

```c
// 0xFBEE0B72DA4A38F0
void _SET_POOL_CUE_STRIKE_OFFSET(int pool, Vector2 offset);
```

## Parameters
* **pool**:
* **offset**:

## Research
```json
{
 "rva": "0x03E91170",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Looks up pool object by handle and stores a 2-float value at +0xbd090. Script passes two inputs divided by 40, or zeros when resetting; likely cue-ball strike offset. | third blind reading agrees: _SET_POOL_CUE_STRIKE_OFFSET"
}
```
