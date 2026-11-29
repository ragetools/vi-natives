---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_SOUNDBANK_SOUND_CREATE

```c
// 0xEA8BDD2E7DA931BA
int _AUDIO_SOUNDBANK_SOUND_CREATE(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BF1FC0",
 "calls": 19,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(bank, sound hash, script struct) -> id: FUN_144c0e9c0 indexes the E pool and FUN_144862a20 searches or claims a slot of the F pool (100 x 0xa0 at 0x14aa4e820) for the hash and returns its index; sorts just before _AUDIO_SOUNDBANK_SOUND_IS_PLAYING"
}
```
