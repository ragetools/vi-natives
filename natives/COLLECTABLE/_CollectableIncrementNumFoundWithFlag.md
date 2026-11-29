---
ns: COLLECTABLE
confidence: rage.tools exe-behaviour-medium
---
## _COLLECTABLE_INCREMENT_NUM_FOUND_WITH_FLAG

```c
// 0x412701E11D67D939
void _COLLECTABLE_INCREMENT_NUM_FOUND_WITH_FLAG(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CCF4A0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(collectable, n, bool): record vfunc +0x78(n, bool), the call _COLLECTABLE_INCREMENT_NUM_FOUND makes as +0x78(n, 1); scripts pass 1 for the last item of a loop and 0 for the rest; X_SUFFIX sorts just before X; the flag's meaning is not shown"
}
```
