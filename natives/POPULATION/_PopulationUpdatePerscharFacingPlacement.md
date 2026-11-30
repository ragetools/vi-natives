---
ns: POPULATION
aliases: ["PROTAGONIST_IS_SWITCHING"]
confidence: rage.tools estimate low
---
## _POPULATION_UPDATE_PERSCHAR_FACING_PLACEMENT

```c
// 0x306AFA331466B2DB
BOOL _POPULATION_UPDATE_PERSCHAR_FACING_PLACEMENT();
```

## Return value

## Research
```json
{
 "rva": "0x04BD3960",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "POPULATION::_POPULATION_UPDATE_PERSCHAR_FACING_PLACEMENT",
 "estimate_confidence": "low",
 "estimate_evidence": "needs +0x2ac != -1; selects slot 1 (+0x2b1=1), sums point distances up to index +0x2ac, sets slot+400 bit 0x10 and +0x194 index, writes the sum into the entity's entries; slot-1 twin of 0xCD61; renamed from PROTAGONIST_IS_SWITCHING (out of order)"
}
```
