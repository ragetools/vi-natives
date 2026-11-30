---
ns: CLOCK
confidence: rage.tools exe-ghidra-medium
---
## _GET_SKY_TIME_OF_DAY

```c
// 0xA1522E40CA1C2973
float _GET_SKY_TIME_OF_DAY();
```

## Return value

## Research
```json
{
 "rva": "0x03C0C6A0",
 "calls": 53,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> float global DAT_148617fc0 (read by ~10 engine functions). Scripts test 0.2 <= t <= 0.8 (daytime) and then SET_CLOCK_TIME(2,0,0,0) or (10,20,30): a normalised 0..1 day fraction. Exact noun a guess; sorts after GET_SCREEN_COORD_FROM_WORLD_COORD.",
 "estimate": "CLOCK::_GET_SKY_TIME_OF_DAY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> float global DAT_148617fc0 (read by about ten engine functions); scripts test 0.25 <= t <= 0.73 (06:00..17:30) beside SET_CLOCK_TIME/PAUSE_CLOCK. The bracket conflicts with GET_STATUS_OF_LOAD_MISSION_CREATOR_PHOTO, so the wording is forced"
}
```
