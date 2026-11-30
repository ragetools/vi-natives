---
ns: POPULATION
confidence: rage.tools estimate low
---
## _POPULATION_CLEAR_PLACED_PERSCHARS

```c
// 0x5CC0CC02DE7DCDBB
void _POPULATION_CLEAR_PLACED_PERSCHARS();
```

## Research
```json
{
 "rva": "0x04BD3620",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "POPULATION::_POPULATION_CLEAR_PLACED_PERSCHARS",
 "estimate_confidence": "low",
 "estimate_evidence": "manager DAT_14a4b9c50: clears list +0x364, releases slots +0x298/+0x290 (entity via 140e8f270), clears bit 0x10 at slot+400, zeroes +0x250..+0x2b3, +0x2ac=-1; story000 calls it after releasing partner perschar ownership"
}
```
