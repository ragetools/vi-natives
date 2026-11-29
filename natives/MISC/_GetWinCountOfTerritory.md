---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_WIN_COUNT_OF_TERRITORY

```c
// 0x1D8CEC47A52B0F48
unsigned int _GET_WIN_COUNT_OF_TERRITORY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0CC90",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_WIN_COUNT_OF_TERRITORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash) -> compound record (142ace490) uint +0x34; scripts increment it once through 0xDA0EE192(hash, n+1) and use it as a System.Random seed (n % 3); the estimate GET_WEATHER_TYPE_HASH_FROM_INDEX is wrong; noun a guess"
}
```
