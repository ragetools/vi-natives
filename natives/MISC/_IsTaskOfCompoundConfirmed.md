---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_TASK_OF_COMPOUND_CONFIRMED

```c
// 0x90D0F9EF97816486
BOOL _IS_TASK_OF_COMPOUND_CONFIRMED(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0F0E0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_IS_TASK_OF_COMPOUND_CONFIRMED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, item hash): 142afa460 entry of the compound item map (+0x80/+0x88) -> returns item definition +0x10 (target) <= entry ushort[1]; ushort[1] is the confirmed count that 0x468C copies from ushort[0] (posting event 4); 0x2F2C tests ushort[0], 0xCD56 reads byte +5; scripts: if this == 0 then 0x1D7F(...,0); ordered D862 < 2F2C < 90D0 < CD56 before _IS_TEXTURE_IN_DICT"
}
```
