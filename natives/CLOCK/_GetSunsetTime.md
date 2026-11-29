---
ns: CLOCK
aliases: ["GET_TV_VOLUME"]
confidence: rage.tools exe-behaviour-medium
---
## _GET_SUNSET_TIME

```c
// 0xCEA3CA9CBC0E6009
float _GET_SUNSET_TIME();
```

## Return value

## Research
```json
{
 "rva": "0x03C0C910",
 "calls": 6,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> float: global DAT_148617fcc * 24.0; the upper bound of the same daylight test as 0x60C3 (hours < this - 1)",
 "scripthook_vi_guess": "GET_TV_VOLUME",
 "scripthook_vi_confidence": "inferred-medium"
}
```
