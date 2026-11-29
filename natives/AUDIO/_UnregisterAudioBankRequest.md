---
ns: AUDIO
confidence: rage.tools estimate low
---
## _UNREGISTER_AUDIO_BANK_REQUEST

```c
// 0x8B892584415E06FD
void _UNREGISTER_AUDIO_BANK_REQUEST(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BFA8C0",
 "calls": 18,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_UNREGISTER_AUDIO_BANK_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: hash -> erases the entry from hash map DAT_147efe930/938 (145abce50 + free 0x20); pairs with register 0x53B5 (0x4bf7aa0), callback register 0xD3DC and status 0xBE5C (sorts just after IS_ANY_SPEECH_PLAYING, so the noun starts AUDIO-like); callback unregister 0x8F6C follows it at call sites; bank is a guess"
}
```
