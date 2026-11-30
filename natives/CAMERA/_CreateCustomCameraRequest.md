---
ns: CAMERA
aliases: ["_CREATE_QUERY_OBJECT"]
confidence: rage.tools exe-ghidra-consensus
---
## _CREATE_CUSTOM_CAMERA_REQUEST

```c
// 0x4E5018D56E5FBB01
Any _CREATE_CUSTOM_CAMERA_REQUEST();
```

## Return value

## Research
```json
{
 "rva": "0x03212AD0",
 "calls": 18,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "Zero-arg factory: 143216940 instantiates script type 0xE54DC5DCC6C17D55 (pool 0x148012cc0). Every site builds a {Hash(\"script_custom_camera\"), name} pair right after storing it, beside CREATE_CAMERA_WITH_PARAMS. | blind second reading: _CREATE_CUSTOM_CAMERA_CONTROLLER"
}
```
