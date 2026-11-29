---
ns: PED
aliases: ["GET_IS_PED_RESPONDING_TO_POSITIVE_INTERACTION"]
confidence: rage.tools exe-behaviour-medium
---
## _GET_IS_PED_SAYING_HELLO_TO_PED

```c
// 0x14C1554868ED714E
BOOL _GET_IS_PED_SAYING_HELLO_TO_PED(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCB3E0",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(ped, other) -> bool: response comp FUN_144f013e0 -> FUN_144f01450 current reaction; target +0x68 == other, state +0x124c == 2, and FUN_1443bba10(+0x1258) is one of 'greet' 0x3F3E7468, 0xD940BD35, 0x4881622D; _GET_IS_PED_INSULTING_PED tests 'insult' 0x04992367 on the same record; the word is chosen to sort after INSULTING",
 "scripthook_vi_guess": "GET_IS_PED_RESPONDING_TO_POSITIVE_INTERACTION",
 "scripthook_vi_confidence": "inferred-medium"
}
```
