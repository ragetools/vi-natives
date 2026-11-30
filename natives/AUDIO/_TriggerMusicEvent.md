---
ns: AUDIO
aliases: ["_TRIGGER_MUSIC_EVENT_WITH_HASH"]
confidence: rage.tools exe-ghidra
---
## _TRIGGER_MUSIC_EVENT

```c
// 0x4B2BD70BFA29E6A0
BOOL _TRIGGER_MUSIC_EVENT(Hash p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BFA2B0",
 "calls": 2149,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Hashes into the music manager (+0x130) through the event lookup PREPARE_MUSIC_EVENT and CANCEL_MUSIC_EVENT share and triggers it, returns BOOL; 2154 call sites; official GTA V name, unused, in window TASK_WARP_.. < x < UNFREEZE_.."
}
```
