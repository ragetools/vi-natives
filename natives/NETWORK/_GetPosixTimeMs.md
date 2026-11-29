---
ns: NETWORK
confidence: rage.tools estimate low
---
## _GET_POSIX_TIME_MS

```c
// 0x92024E199580110E
Any _GET_POSIX_TIME_MS();
```

## Return value

## Research
```json
{
 "rva": "0x04C13C10",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "NETWORK::_GET_POSIX_TIME_MS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: no args -> 64-bit: 14034c8c0(&t, 0), a cached wall clock refreshed every 60000 ms (140266b50) plus ticks; callers subtract stored values and compare with 0x1D4C0 (120000 ms); between 0xEE08 and 0x30B2; the epoch is not confirmed"
}
```
