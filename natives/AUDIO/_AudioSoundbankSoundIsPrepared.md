---
ns: AUDIO
aliases: ["AUDIO_ZONE_IS_PLAYING"]
confidence: rage.tools exe-ghidra-consensus
---
## _AUDIO_SOUNDBANK_SOUND_IS_PREPARED

```c
// 0xF705EC66ECA84EBE
BOOL _AUDIO_SOUNDBANK_SOUND_IS_PREPARED(int sound);
```

## Parameters
* **sound**:

## Return value

## Research
```json
{
 "rva": "0x04BF20E0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Returns a virtual query (+0x20) on a soundbank-sound slot (100 x 0xA0 pool); between _AUDIO_SOUNDBANK_SOUND_IS_PLAYING and _PLAY, with a _PREPARE sibling; exact state queried is a guess. | blind second reading: _AUDIO_SOUNDBANK_SOUND_IS_PREPARED"
}
```
