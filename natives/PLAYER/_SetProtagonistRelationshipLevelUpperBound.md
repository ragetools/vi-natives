---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _SET_PROTAGONIST_RELATIONSHIP_LEVEL_UPPER_BOUND

```c
// 0xB73A05ABFF4ED420
void _SET_PROTAGONIST_RELATIONSHIP_LEVEL_UPPER_BOUND(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04508900",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(int) -> FUN_145f18400: player manager +0x188 = value, the upper clamp of the relationship level +0x17c; fed _GET_RELATIONSHIP_STAT_INT(0x6C5A40F2) unless flags 0xF5E93497/0xFE86C6B5, else 0x1801667A89FC9FD1 (the reset)"
}
```
