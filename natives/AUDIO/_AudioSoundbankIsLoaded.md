---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_SOUNDBANK_IS_LOADED

```c
// 0x89AAC13D88289B4E
BOOL _AUDIO_SOUNDBANK_IS_LOADED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF1EC0",
 "calls": 80,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(bank) -> bool: FUN_145e90090 indexes the E pool (40 x 0x68 at 0x14aa4d770) and returns vfunc +0x20 (the ready slot, as 0x18FA for items); scripts test it before using a bank; sorts _AUDIO_SOUNDBANK_CREATE < x < 0xA842"
}
```
