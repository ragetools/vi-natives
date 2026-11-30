---
ns: STATS
aliases: ["STAT_ID_SET_HASH"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _STAT_ID_SET_GXT_LABEL

```c
// 0xFE12A1B36E5B0A71
void _STAT_ID_SET_GXT_LABEL(Any* statId, Hash label);
```

## Parameters
* **statId**:
* **label**:

## Research
```json
{
 "rva": "0x04464060",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Resolves the stat id, checks it as STAT_ID_IS_VALID does, then service vfunc +0x98 stores the 32-bit value with save flag 1; the only official name between STAT_ID_SET_FLOAT and STAT_ID_SET_INT. | adjudicated (A)"
}
```
