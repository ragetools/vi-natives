---
ns: CAMERA
confidence: rage.tools exe-behaviour
---
## _RESET_GAMEPLAY_CAM_PITCH

```c
// 0x57A5A5F896D33466
void _RESET_GAMEPLAY_CAM_PITCH();
```

## Research
```json
{
 "rva": "0x03CD6290",
 "calls": 9,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "() -> void: 14422d120(0), same read, resets only the pitch (141b43db0 writes 0x149a627a4/a8); sorts after 0x4AFC and before _RESET_MILLISECONDS_PER_GAME_MINUTE"
}
```
