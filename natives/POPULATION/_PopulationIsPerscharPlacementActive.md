---
ns: POPULATION
aliases: ["PLAYABLE_CHARACTER_SWITCH_ALLOWED"]
confidence: rage.tools estimate low
---
## _POPULATION_IS_PERSCHAR_PLACEMENT_ACTIVE

```c
// 0x856018E0E00F1318
BOOL _POPULATION_IS_PERSCHAR_PLACEMENT_ACTIVE();
```

## Return value

## Research
```json
{
 "rva": "0x04BD37C0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "POPULATION::_POPULATION_IS_PERSCHAR_PLACEMENT_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "returns DAT_14a4b9c50 slot pointer (+0x290/+0x298 chosen by +0x2b1) != 0; story000 returns state 6 when true; renamed from PLAYABLE_CHARACTER_SWITCH_ALLOWED, which sorts outside its neighbours"
}
```
