---
ns: VOLUME
aliases: ["_IS_VOLUME_LOCK_REQUEST_VALID_2", "IS_VOLUME_LOCK_REQUEST_VALID"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_VEHICLE_WORLD_LOCK_REQUEST_VALID

```c
// 0x594E7932095759AD
BOOL _IS_VEHICLE_WORLD_LOCK_REQUEST_VALID(int request);
```

## Parameters
* **request**:

## Return value

## Research
```json
{
 "rva": "0x04A8AC30",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Byte index into lock-request array (SharedBy5 with volume natives, stride 0x100), returns +0xf8 bit 0; scripts call _RELEASE_LOCK_VOLUME when true. Window IS_VEHICLE_WINDOW_INTACT..IS_VEHICLE_WRECKED forbids the guide's VOLUME name. | third blind reading agrees: _IS_VEHICLE_WORLD_LOCK_REQUEST_VALID"
}
```
