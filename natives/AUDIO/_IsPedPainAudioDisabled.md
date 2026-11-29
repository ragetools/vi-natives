---
ns: AUDIO
confidence: rage.tools exe-behaviour
---
## _IS_PED_PAIN_AUDIO_DISABLED

```c
// 0xC02AB9DC172DC0E7
BOOL _IS_PED_PAIN_AUDIO_DISABLED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF43A0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(ped) -> bool: speech component FUN_145009180 byte +0x4A bit 0x4 (true without a component); DISABLE_PED_PAIN_AUDIO (0x6BF04F17) writes exactly that bit (AND 0xFB / OR); scripts call DISABLE_PED_PAIN_AUDIO(ped,0) when it returns true; IS_AMBIENT_SPEECH_DISABLED reads bit 0x8 of the same byte"
}
```
