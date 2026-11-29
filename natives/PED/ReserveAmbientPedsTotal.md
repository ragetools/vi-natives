---
ns: PED
aliases: ["_RESERVE_AMBIENT_PEDS"]
confidence: rage.tools exe-behaviour+list
---
## RESERVE_AMBIENT_PEDS_TOTAL

```c
// 0x2570FD4B126A7D4C
void RESERVE_AMBIENT_PEDS_TOTAL(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD4A60",
 "calls": 26,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "int -> FUN_144be45a0: the current script thread record (FUN_144f61e80/FUN_144f61f30) +0x3b1 reserved count is raised to the argument and the global total DAT_14a9ec590 adjusted; 0xE01E29BB0FF71F45 adds to the same count; RDR2 pair sorts TOTAL before the plain name, as the handlers lie; called with _GET_NUM_RESERVED_AMBIENT_PEDS_DESIRED and _UNRESERVE_AMBIENT_PEDS"
}
```
