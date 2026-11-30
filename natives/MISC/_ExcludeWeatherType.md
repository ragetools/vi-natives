---
ns: MISC
aliases: ["_ENABLE_WEATHER_PRESET"]
confidence: rage.tools exe-ghidra-consensus
---
## _EXCLUDE_WEATHER_TYPE

```c
// 0x393BEE86D6E94CF2
void _EXCLUDE_WEATHER_TYPE(Hash weatherType);
```

## Parameters
* **weatherType**:

## Research
```json
{
 "rva": "0x03E84000",
 "calls": 48,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "stub: lock only, argument unused; scripts pass rainy weather hashes (rain, shower, drizzle, hurricane, am_heavyrain_au) right after forcing SET_WEATHER_TYPE(am_clear_au), as if barring them | blind second reading: _EXCLUDE_WEATHER_TYPE"
}
```
