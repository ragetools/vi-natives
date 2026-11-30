---
ns: MISC
confidence: rage.tools exe-ghidra-adjudicated
---
## _LAUNCH_GAME_MODE

```c
// 0xEC53DB2D723600CC
int _LAUNCH_GAME_MODE(Hash gameModeHash);
```

## Parameters
* **gameModeHash**:

## Return value

## Research
```json
{
 "rva": "0x03C0F4D0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Returns 8 unless the hash is 0x1DE05EB0; then builds 'americas://%s/startContent?MODE=%s' with Story000 and passes it to 142931d00 on the game mode singleton. gamemodes.cs calls it where an SC inbox reward would otherwise be given. | adjudicated (A)"
}
```
