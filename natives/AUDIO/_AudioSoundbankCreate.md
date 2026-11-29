---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _AUDIO_SOUNDBANK_CREATE

```c
// 0x75974C32670BA685
int _AUDIO_SOUNDBANK_CREATE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF1E60",
 "calls": 473,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(hash, bool) -> slot: 144c0ea10 finds or creates a slot in the 40 x 0x68 pool at 14aa4d770 keyed by hash; vtable init 141c178e0 resolves a game object of type 0x31 (store 1) and collects its bank list (+0x48/+0x50), which A842 (140a7df00) loads into the script bank slots (DAT_14ab73a30, AMBIENT_SCRIPT_SLOT_*); the noun is a guess"
}
```
