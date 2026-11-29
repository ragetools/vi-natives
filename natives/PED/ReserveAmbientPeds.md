---
ns: PED
aliases: ["_RESERVE_AMBIENT_PEDS_TOTAL"]
confidence: rage.tools exe-behaviour+list
---
## RESERVE_AMBIENT_PEDS

```c
// 0xE01E29BB0FF71F45
void RESERVE_AMBIENT_PEDS(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD4AB0",
 "calls": 11,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "int -> FUN_144be4540: FUN_144be45a0(thread+0x3b1 + n), reserving n more ambient peds for the current script; sits right after 0x2570FD4B126A7D4C (RESERVE_AMBIENT_PEDS_TOTAL), RDR2 order"
}
```
