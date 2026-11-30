---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _SET_MAX_HEALTH_RECHARGE_PERCENT

```c
// 0xDAF07979EB8FCFB3
void _SET_MAX_HEALTH_RECHARGE_PERCENT(Ped p0, float percent);
```

## Parameters
* **p0**:
* **percent**:

## Research
```json
{
 "rva": "0x04BD7450",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Writes float +8 of the health-recharge record that _SET_HEALTH_RECHARGE_MULTIPLIER uses, then refreshes; story000 passes 0.5 with recharge 2.0 and -1.0 with recharge 1.0 on reset. | blind second reading: _SET_MAX_HEALTH_RECHARGE_LIMIT"
}
```
