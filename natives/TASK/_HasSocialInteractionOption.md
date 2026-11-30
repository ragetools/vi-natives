---
ns: TASK
confidence: rage.tools exe-ghidra-consensus
---
## _HAS_SOCIAL_INTERACTION_OPTION

```c
// 0x1D6795A831C2BBC8
BOOL _HAS_SOCIAL_INTERACTION_OPTION(Ped p0, Ped target, int mode);
```

## Parameters
* **p0**:
* **target**:
* **mode**:

## Return value

## Research
```json
{
 "rva": "0x044BF9C0",
 "calls": 5,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "FUN_1444f4a00(ped, other, mode): mode 3 health state + carry slots < 2, mode 2 component flags/relationship checks, mode 1 the FUN_1436c4310 check 0x4FC2 uses; story tests player vs perschar ped after 0xAE3B | blind second reading: _HAS_SOCIAL_INTERACTION_AVAILABLE"
}
```
