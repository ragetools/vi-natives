---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_REGION_INACTIVE

```c
// 0x1911CB718B03970E
void _SET_REGION_INACTIVE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E91490",
 "calls": 11,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_REGION_INACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id): FUN_142b1ac10 removes the id from the stack at 0x1498f8058 (count 0x1498f8054), popping it when on top; part of the manager at 0x1498f8030..0x1498f8128 that 0x3F78 / 0xB405 / 0x05A3 also use; only gamemodes; subsystem unknown; between SET_RANDOM_WEATHER_TYPE and SET_SNOW"
}
```
