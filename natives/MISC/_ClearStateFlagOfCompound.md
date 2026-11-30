---
ns: MISC
confidence: rage.tools exe-ghidra-adjudicated
---
## _CLEAR_STATE_FLAG_OF_COMPOUND

```c
// 0xED8DCFCD7DCDCE0C
void _CLEAR_STATE_FLAG_OF_COMPOUND(Hash compound, int flags);
```

## Parameters
* **compound**:
* **flags**:

## Research
```json
{
 "rva": "0x03C066A0",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(compound, mask): clears the mask bits of the compound record's +0x30 word (142afa5f0) and posts a change event only when it changed; the clear partner of _SET_STATE_FLAG_OF_COMPOUND. compoundkoltstashhouse/kingfishers pass 16/32. | adjudicated (new)"
}
```
