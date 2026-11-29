---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _ADD_SCRIPTED_MUSIC_CALLBACK

```c
// 0x363FB0C93D3B5E5D
int _ADD_SCRIPTED_MUSIC_CALLBACK(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF0F30",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(int type,Delegate)->int: FUN_144c10280 checks the delegate and registers it with the music manager DAT_14ab73228 via FUN_144531760, the sibling of 0xFDA0's FUN_144531800 (_ADD_SCRIPTED_MUSIC_EVENT_CALLBACK low, which takes a hash instead of the type); scripts pass 9, 13, 17 and keep the handle; sorts before ADD_SCRIPTED_MUSIC_EVENT_CALLBACK"
}
```
