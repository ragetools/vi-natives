---
ns: AUDIO
confidence: rage.tools exe-ghidra-consensus-3
---
## _ADD_RADIO_STATION_CALLBACK

```c
// 0x091882DE52B6EA54
int _ADD_RADIO_STATION_CALLBACK(Any* callback);
```

## Parameters
* **callback**:

## Return value

## Research
```json
{
 "rva": "0x04BF0E20",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "FUN_144c10420 checks the delegate and registers it with the radio manager (FUN_14245fc90), -1 on failure; scripts set it beside the entity radio emitter callbacks 0x0EBE/0x162F | third blind reading agrees: _ADD_RADIO_STATION_CHANGED_CALLBACK"
}
```
