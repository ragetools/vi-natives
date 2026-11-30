---
ns: MISC
aliases: ["_SET_SECTION_FLAG_OF_COMPOUND"]
confidence: rage.tools estimate low
---
## _SET_SCRIPT_STATE_BIT_OF_COMPOUND

```c
// 0xBA025254EF860BBA
void _SET_SCRIPT_STATE_BIT_OF_COMPOUND(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C16070",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_SET_SCRIPT_STATE_BIT_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "compound record (142afa5f0) sets/clears bit 0..4 of its first bitset (thunk 142afa6e0); 11 calls in one compound script"
}
```
