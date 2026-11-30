---
ns: STATS
confidence: rage.tools exe-ghidra-medium
---
## _STAT_GOLF_ROUND_STARTED

```c
// 0x1EBA27D032078FA0
void _STAT_GOLF_ROUND_STARTED(Hash course, Hash mode);
```

## Parameters
* **course**:
* **mode**:

## Research
```json
{
 "rva": "0x04463900",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Posts message 0xb5 (1433338b0); golf program passes the course hash (dinogolf/0x26456FD0/0xFA872B31) when Global_190 differs, then stores the course in Global_190 that the round-end call clears",
 "estimate": "STATS::_STAT_GOLF_ROUND_STARTED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (course hash, mode hash) -> 1433338b0 posts message 0xb5; callers pass the course (dinogolf/0x26456FD0/0xFA872B31) and 0x16595A36/0xFEAAAA45, then store the course in Global_190 that 0x0EC0B5A6 clears"
}
```
