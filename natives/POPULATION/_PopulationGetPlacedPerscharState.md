---
ns: POPULATION
confidence: rage.tools estimate low
---
## _POPULATION_GET_PLACED_PERSCHAR_STATE

```c
// 0x3C60D2EF44883225
int _POPULATION_GET_PLACED_PERSCHAR_STATE();
```

## Return value

## Research
```json
{
 "rva": "0x04BD3720",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "POPULATION::_POPULATION_GET_PLACED_PERSCHAR_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> int: stub, writes constant 0 under the 14aad44e0 lock; story000 tests it == 0 before calling 0x1BA2; only the bracket and position (between 0x1BA2 and 0x5079) give the name"
}
```
