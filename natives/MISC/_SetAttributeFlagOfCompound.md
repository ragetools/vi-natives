---
ns: MISC
aliases: ["_SET_ATTACK_FLAG_OF_COMPOUND"]
confidence: rage.tools estimate low
---
## _SET_ATTRIBUTE_FLAG_OF_COMPOUND

```c
// 0xE34666972583A6E1
void _SET_ATTRIBUTE_FLAG_OF_COMPOUND(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C12700",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_SET_ATTRIBUTE_FLAG_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, bit, BOOL): FUN_142afa5f0 finds the compound record by hash and sets/clears bit `flag` of the bitset at +0x24 (same record as the compound setters); 0x36E7F7BD sets flag 6 on enter and clears it on exit."
}
```
