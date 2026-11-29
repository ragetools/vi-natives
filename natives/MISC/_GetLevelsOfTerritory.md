---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_LEVELS_OF_TERRITORY

```c
// 0x42941DA5FAB0C91A
Entity _GET_LEVELS_OF_TERRITORY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0B730",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_LEVELS_OF_TERRITORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash) -> array view {compound record (142af84b0) +0xc0, ushort count +0xc8, element size 0x1c}; scripts walk the 28-byte entries matching byte +4 and keep the highest; sibling arrays +0xa0 (0xAC82) and +0xb0 (0xEA6B); noun a guess"
}
```
