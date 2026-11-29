---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _CHANGE_PLAYER_PERSCHAR_ASYNC

```c
// 0xA0A1CFBB9A79C349
Any _CHANGE_PLAYER_PERSCHAR_ASYNC(unsigned int p0, BOOL p1, BOOL p2, BOOL p3, Any p4, int p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x044FCE20",
 "calls": 63,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "(perschar hash, bool, bool, bool, cancel token, caller id) -> System.Threading.Tasks.Task: FUN_14284aa10 resolves the perschar (FUN_144fcd1c0, +0x180 ped) and switches the player to it, storing target +0x10 and flags +0x15; literals player_jason 0x072B3FF4 / player_lucia 0xD058819F; scripts poll Task.get_IsCompleted"
}
```
