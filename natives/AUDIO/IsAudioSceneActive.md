---
ns: AUDIO
aliases: ["_0xBE5C23272279A9D1"]
confidence: rage.tools exe-behaviour+list-medium
---
## IS_AUDIO_SCENE_ACTIVE

```c
// 0xBE5C23272279A9D1
BOOL IS_AUDIO_SCENE_ACTIVE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF5660",
 "calls": 23,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "142f050f0: hash map DAT_147efe930/938 (the audio-scene manager whose lists 5BAB/BF1F also write) entry +0x18 active byte; scripts call 0xD103E595AE436C39(hash) (stop) when it is true; sorts after IS_ANY_SPEECH_PLAYING"
}
```
