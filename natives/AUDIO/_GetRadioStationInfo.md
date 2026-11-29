---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _GET_RADIO_STATION_INFO

```c
// 0x677FF584DDFB6EF5
void _GET_RADIO_STATION_INFO(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF49F0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(station hash, &struct): FUN_142462970 copies the 0x18-byte record of that station (hash, +4 hash default 0xA4CB4487, +8 qword, +0x10 dword) from the engine station table; callers pass GET_RADIO_STATION_NAME(i) and a 24-byte buffer; bracket _GET_PLAYING_SPEECH_CONTEXT < x < GET_RADIO_STATION_NAME"
}
```
